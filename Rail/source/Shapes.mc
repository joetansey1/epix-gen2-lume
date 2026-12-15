import Toybox.Graphics;
class PeriodView extends TimeView {
    function initialize(){TimeView.initialize();}
    function hand0(dc){
        dc.setColor(0x12223b,Graphics.COLOR_TRANSPARENT);
        dc.fillPolygon([point(-12,-3),point(68,-4),point(79,-2),point(88,-11),point(99,-9),point(119,0),point(99,9),point(88,11),point(79,2),point(68,4),point(-12,3)]);
    }
    function hand1(dc){
        dc.fillPolygon([point(-12,-3),point(124,-4),point(175,0),point(124,4),point(-12,3)]);
    }
}
