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
