import Toybox.Application;
import Toybox.WatchUi;
import Toybox.Graphics;
import Toybox.System;
import Toybox.Math;
import Toybox.ActivityMonitor;

class HejazApp extends Application.AppBase {
    function initialize() { AppBase.initialize(); }
    function getSettingsView() { return Lume.menu(); }
    function onSettingsChanged() { WatchUi.requestUpdate(); }
    function getInitialView() { return [new DialView()]; }
}

class DialView extends WatchUi.WatchFace {
    private var sleeping = false;
    private var face;
    private var nightDial;
    // Only the active set of graphics is retained. The low-power pass never loads halos.
    function paintLighting(dc,t) {
        var night=Lume.isNight(t.hour,Application.Properties.getValue("Lighting"));
        if(sleeping) {
            dc.setColor(0,0);
            dc.clear();
            dc.setAntiAlias(true);
            dc.setPenWidth(2);
            dc.setColor(night ? 0x6b7046 : 0x58615e,Graphics.COLOR_TRANSPARENT);
            // Alternating sparse ticks and separated hand rails avoid a permanent hub.
            var flip=(t.min%2==0);
            var radius=flip ? 175 : 185;
            for(var i=0;i<12;i++){
                var a=i*Math.PI/6.0;
                var x=Math.sin(a); var y=-Math.cos(a);
                dc.drawLine(208+(x*radius).toNumber(),208+(y*radius).toNumber(),
                    208+(x*(radius+5)).toNumber(),208+(y*(radius+5)).toNumber());
            }
            for(var k=0;k<2;k++){
                var b=(k==0 ? (t.hour%12)*5+t.min/12.0 : t.min)*Math.PI/30.0;
                var u=Math.sin(b); var v=-Math.cos(b);
                var offset=flip ? 3 : -3;
                var len=k==0 ? 124 : 176;
                dc.setPenWidth(k==0 ? 3 : 2);
                dc.drawLine(208+(u*26+offset*v).toNumber(),208+(v*26-offset*u).toNumber(),
                    208+(u*len+offset*v).toNumber(),208+(v*len-offset*u).toNumber());
            }
            dc.setAntiAlias(false);
            return true;
        }
        if(night) {
            face=null;
            if(nightDial==null){nightDial=new NightDial();}
            nightDial.paint(dc,t);
            return true;
        }
        nightDial=null;
        if(face==null){face=WatchUi.loadResource(Rez.Drawables.Dial);}
        return false;
    }
    function initialize() { WatchFace.initialize(); }
    function onLayout(dc) { face=null; nightDial=null; }
    function onEnterSleep() { sleeping = true; WatchUi.requestUpdate(); }
    function onExitSleep() { sleeping = false; WatchUi.requestUpdate(); }

    function stroke(dc, ticks, start, end, width, color) {
        var a = ticks * Math.PI / 30.0;
        var x = Math.sin(a);
        var y = -Math.cos(a);
        dc.setColor(color, Graphics.COLOR_TRANSPARENT);
        dc.setPenWidth(width);
        dc.drawLine(208+(x*start).toNumber(),208+(y*start).toNumber(),
                    208+(x*end).toNumber(),208+(y*end).toNumber());
    }

    function counter(dc,x,value) {
        var txt = value == null ? "--" : value.toString();
        var font = Graphics.FONT_XTINY;
        if (dc.getTextWidthInPixels(txt,font)>63) { font=Graphics.FONT_SYSTEM_XTINY; }
        dc.drawText(x,218-dc.getFontHeight(font)/2,font,txt,Graphics.TEXT_JUSTIFY_CENTER);
    }

    function onUpdate(dc) {
        var t = System.getClockTime();
        if(paintLighting(dc,t)){return;}
        var h = (t.hour%12)*5 + t.min/12.0;
        var m = t.min + (sleeping ? 0.0 : t.sec/60.0);
        dc.setAntiAlias(true);
        var steel = 0x103659;
        dc.drawBitmap(0,0,face);
        var info = ActivityMonitor.getInfo();
        dc.setColor(0x202327,Graphics.COLOR_TRANSPARENT);
        counter(dc,126,info.steps);
        counter(dc,290,info.floorsClimbed);
        stroke(dc,h,-22,119,7,steel);
        stroke(dc,m,-22,176,5,steel);
        if (!sleeping) { stroke(dc,t.sec,-22,180,1,0xAC3822); }
        dc.setColor(steel,Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(208,208,9);
        dc.setColor(sleeping ? 0 : 0xA37639,Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(208,208,4);
        dc.setAntiAlias(false);
    }
}
