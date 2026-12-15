import Toybox.Application;
import Toybox.WatchUi;
import Toybox.Graphics;
import Toybox.System;
import Toybox.Math;

class AlpinistApp extends Application.AppBase {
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
            dc.setColor(night ? 0x407d62 : 0x58615e,Graphics.COLOR_TRANSPARENT);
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
                var len=k==0 ? 111 : 164;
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
    function onUpdate(dc) {
        var t=System.getClockTime();
        if(paintLighting(dc,t)){return;}
        dc.setAntiAlias(true);
        dc.drawBitmap(0,0,face);
        var date=Toybox.Time.Gregorian.info(Toybox.Time.now(),Toybox.Time.FORMAT_SHORT);
        var f=Graphics.FONT_XTINY;
        var txt=date.day.toString();
        if(dc.getTextWidthInPixels(txt,f)>33) { f=Graphics.FONT_SYSTEM_XTINY; }
        dc.setColor(0x131711,Graphics.COLOR_TRANSPARENT);
        dc.drawText(341,208-dc.getFontHeight(f)/2,f,txt,Graphics.TEXT_JUSTIFY_CENTER);
        orient((t.hour%12)*5+t.min/12.0);
        draw0(dc,sleeping);
        orient(t.min+(sleeping ? 0 : t.sec/60.0));
        draw1(dc,sleeping);
        if(!sleeping) {
            orient(t.sec);
            dc.setPenWidth(2);
            dc.setColor(0xe7ba67,Graphics.COLOR_TRANSPARENT);
            dc.drawLine(208-(38*sn).toNumber(),208+(38*cs).toNumber(),208+(172*sn).toNumber(),208-(172*cs).toNumber());
            dot(dc,133,7,0xe7ba67);
            dot(dc,133,5,0xe4f2da);
            dot(dc,0,9,0x795027);
            dot(dc,0,7,0xfff0b0);
            dot(dc,0,4,0xe7ba67);
            dot(dc,0,2,0x091e18);
        }
        dc.setAntiAlias(false);
    }
function draw0(dc,sleeping) {
if (!sleeping) {dc.setColor(0x795027,-1);dc.fillPolygon([point(-12,-4),point(60,-8),point(76,-14),point(91,-9),point(111,0),point(91,9),point(76,14),point(60,8),point(-12,4)]);}
if (!sleeping) {dc.setColor(0xe7ba67,-1);dc.fillPolygon([point(-10,-3),point(60,-7),point(76,-13),point(91,-8),point(111,0),point(91,8),point(76,13),point(60,7),point(-10,3)]);}
if (!sleeping) {dc.setColor(0xfff0b0,-1);dc.fillPolygon([point(13,0),point(60,-7),point(76,-13),point(91,-8),point(111,0)]);}
{dc.setColor(sleeping ? 0x66CBA3 : 0xe4f2da,-1);dc.fillPolygon([point(23,-3),point(58,-5),point(58,5),point(23,3)]);}
{dc.setColor(sleeping ? 0x66CBA3 : 0xe4f2da,-1);dc.fillPolygon([point(62,-5),point(75,-10),point(75,10),point(62,5)]);}
{dc.setColor(sleeping ? 0x66CBA3 : 0xe4f2da,-1);dc.fillPolygon([point(79,-10),point(90,-6),point(99,0),point(90,6),point(79,10)]);}
}
function draw1(dc,sleeping) {
if (!sleeping) {dc.setColor(0x795027,-1);dc.fillPolygon([point(-12,-4),point(128,-7),point(164,0),point(128,7),point(-12,4)]);}
if (!sleeping) {dc.setColor(0xe7ba67,-1);dc.fillPolygon([point(-10,-3),point(128,-6),point(164,0),point(128,6),point(-10,3)]);}
if (!sleeping) {dc.setColor(0xfff0b0,-1);dc.fillPolygon([point(10,0),point(128,-6),point(164,0)]);}
{dc.setColor(sleeping ? 0x66CBA3 : 0xe4f2da,-1);dc.fillPolygon([point(26,-2),point(125,-4),point(145,0),point(125,4),point(26,2)]);}
}
}
