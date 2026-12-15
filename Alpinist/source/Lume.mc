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
        extra=WatchUi.loadResource(Rez.Drawables.NightPip);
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
        var date=Toybox.Time.Gregorian.info(Toybox.Time.now(),Toybox.Time.FORMAT_SHORT);
        var f=Graphics.FONT_XTINY;
        var txt=date.day.toString();
        if(dc.getTextWidthInPixels(txt,f)>33){f=Graphics.FONT_SYSTEM_XTINY;}
        dc.setColor(0x768b81,Graphics.COLOR_TRANSPARENT);
        dc.drawText(341,208-dc.getFontHeight(f)/2,f,txt,Graphics.TEXT_JUSTIFY_CENTER);
        hand(dc,hour,(t.hour%12)*5+t.min/12.0);
        hand(dc,minute,t.min+t.sec/60.0);
        var a=t.sec*Math.PI/30.0;
        dc.setPenWidth(1);
        dc.setColor(0x393628,Graphics.COLOR_TRANSPARENT);
        dc.drawLine(208-(38*Math.sin(a)).toNumber(),208+(38*Math.cos(a)).toNumber(),208+(172*Math.sin(a)).toNumber(),208-(172*Math.cos(a)).toNumber());
        dc.drawBitmap(192+(133*Math.sin(a)).toNumber(),192-(133*Math.cos(a)).toNumber(),extra);
        dc.setAntiAlias(false);
    }
}
