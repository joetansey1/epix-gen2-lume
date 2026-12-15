import Toybox.Application;
import Toybox.WatchUi;
import Toybox.Graphics;
import Toybox.System;
import Toybox.Math;

class ReducedApp extends Application.AppBase {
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
            dc.setColor(night ? 0x527851 : 0x58615e,Graphics.COLOR_TRANSPARENT);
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
                var len=k==0 ? 106 : 148;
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

    private var sn;
    private var cs;
    function orient(ticks) {
        var a=ticks*Math.PI/30.0;
        sn=Math.sin(a);
        cs=Math.cos(a);
    }
    function point(l,w) {
        return [208+(l*sn+w*cs).toNumber(),208+(-l*cs+w*sn).toNumber()];
    }
    function dot(dc,r,size,c) {
        dc.setColor(c,Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(208+(r*sn).toNumber(),208-(r*cs).toNumber(),size);
    }
    function baton(dc,ticks,r,w) {
        orient(ticks);
        if(!sleeping) {
            dc.setColor(0xfaf9f4,Graphics.COLOR_TRANSPARENT);
            dc.fillPolygon([point(-14,-3),point(r-10,-w),point(r,0),point(r-10,w),point(-14,3)]);
        }
        dc.setColor(sleeping ? 0x78cab2 : 0xeee8cd,Graphics.COLOR_TRANSPARENT);
        dc.fillPolygon([point(29,-2),point(r-13,-2),point(r-13,2),point(29,2)]);
    }

    function onUpdate(dc) {
        var t=System.getClockTime();
        if(paintLighting(dc,t)){return;}
        dc.setAntiAlias(true);
        dc.drawBitmap(0,0,face);
        orient(t.sec);
        dc.setPenWidth(2);
        dc.setColor(0xfaf9f4,Graphics.COLOR_TRANSPARENT);
        dc.drawLine(309-(10*sn).toNumber(),208+(10*cs).toNumber(),309+(40*sn).toNumber(),208-(40*cs).toNumber());
        dc.fillCircle(309,208,4);
        dc.setColor(0x444444,Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(309,208,1);
        baton(dc,(t.hour%12)*5+t.min/12.0,106,5);
        baton(dc,t.min+(sleeping ? 0 : t.sec/60.0),148,4);
        if(!sleeping) {
            dc.setColor(0xfaf9f4,Graphics.COLOR_TRANSPARENT);
            dc.setPenWidth(2);
            dc.drawLine(208,42,208,254);
            dc.fillPolygon([[203,79],[208,63],[213,79]]);
            dc.setPenWidth(4);
            dc.drawLine(208,235,208,258);
            dc.fillCircle(208,208,7);
            dc.setColor(0x666666,Graphics.COLOR_TRANSPARENT);
            dc.fillCircle(208,208,3);
        }
        dc.setAntiAlias(false);
    }
}
