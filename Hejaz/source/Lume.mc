import Toybox.Application;
import Toybox.Graphics;
import Toybox.Math;
import Toybox.WatchUi;

module Lume {
    function isNight(hour, mode) {
        if (mode == 1) { return false; }
        if (mode == 2) { return true; }
        return hour >= 19 || hour < 7;
    }
    function menu() {
        var m = new WatchUi.Menu2({:title=>"Dial lighting"});
        var current = Application.Properties.getValue("Lighting");
        var titles = ["Auto", "Day", "Night"];
        for (var i=0; i<3; i++) {
            m.addItem(new WatchUi.MenuItem(titles[i], i==current ? "Selected" : null, i, null));
        }
        m.setFocus(current);
        return [m,new LightingDelegate()];
    }
}
class LightingDelegate extends WatchUi.Menu2InputDelegate {
    function initialize() { Menu2InputDelegate.initialize(); }
    function onSelect(item) {
        Application.Properties.setValue("Lighting",item.getId());
        WatchUi.popView(WatchUi.SLIDE_IMMEDIATE);
        WatchUi.requestUpdate();
    }
}
class NightDial {
    var dial;
    var hour;
    var minute;
    var extra;
    function initialize() {
        dial=WatchUi.loadResource(Rez.Drawables.NightDial);
        hour=WatchUi.loadResource(Rez.Drawables.HourLume);
        minute=WatchUi.loadResource(Rez.Drawables.MinuteLume);

    }
    // Coordinates are measured from the pivot in a narrow transparent asset.
    function hand(dc,bitmap,ticks) {
        var xf = new Graphics.AffineTransform();
        xf.translate(208.0,208.0);
        xf.rotate(ticks * Math.PI / 30.0);
        xf.translate(-32.0,-210.0);
        dc.drawBitmap2(0,0,bitmap,{:transform=>xf,:filterMode=>Graphics.FILTER_MODE_BILINEAR});
    }
    function seconds(dc,x,y,start,end,sec) {
        var a=sec*Math.PI/30.0;
        var u=Math.sin(a);
        var v=-Math.cos(a);
        dc.setColor(0x53645c,Graphics.COLOR_TRANSPARENT);
        dc.setPenWidth(2);
        dc.drawLine(x-(start*u).toNumber(),y-(start*v).toNumber(),x+(end*u).toNumber(),y+(end*v).toNumber());
        dc.fillCircle(x,y,3);
    }
    function paint(dc,t) {
        dc.setAntiAlias(true);
        dc.drawBitmap(0,0,dial);
        var info=Toybox.ActivityMonitor.getInfo();
        dc.setColor(0x75847c,Graphics.COLOR_TRANSPARENT);
        var vals=[info.steps,info.floorsClimbed];
        for(var k=0;k<2;k++){
            var txt=vals[k]==null ? "--" : vals[k].toString();
            var f=dc.getTextWidthInPixels(txt,Graphics.FONT_XTINY)>63 ? Graphics.FONT_SYSTEM_XTINY : Graphics.FONT_XTINY;
            dc.drawText(126+164*k,218-dc.getFontHeight(f)/2,f,txt,Graphics.TEXT_JUSTIFY_CENTER);
        }
        hand(dc,hour,(t.hour%12)*5+t.min/12.0);
        hand(dc,minute,t.min+t.sec/60.0);
        seconds(dc,208,208,22,180,t.sec);
        dc.setAntiAlias(false);
    }
}
