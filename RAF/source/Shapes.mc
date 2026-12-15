class PeriodView extends TimeView { function initialize() { TimeView.initialize(); }
function hand0(dc) {
dc.setColor(0x102744,Graphics.COLOR_TRANSPARENT);dc.fillPolygon([point(-14,-3),point(89,-7),point(124,0),point(89,7),point(-14,3)]);
dc.setColor(0x254b79,Graphics.COLOR_TRANSPARENT);dc.fillPolygon([point(0,0),point(89,-6),point(120,0)]);
}
function hand1(dc) {
dc.setColor(0x102744,Graphics.COLOR_TRANSPARENT);dc.fillPolygon([point(-14,-3),point(153,-4),point(188,0),point(153,4),point(-14,3)]);
dc.setColor(0x254b79,Graphics.COLOR_TRANSPARENT);dc.fillPolygon([point(0,0),point(153,-3),point(184,0)]);
}
}
