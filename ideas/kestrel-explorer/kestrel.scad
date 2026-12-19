// Kestrel-class explorer: an original starship design, 3D printable.
// Units: mm. Assembled length ~220 mm at scale 1 (scale in your slicer).
// x = forward, y = port (left), z = up.
//
// part = "assembled"  preview of the finished ship
//        "plate"      every printable part laid out flat
//        "command_top", "command_bottom", "body_left", "body_right",
//        "nacelle_top", "nacelle_bottom", "strut"   single parts
//
// Every part prints on a flat cut face with no supports. Parts line up
// on pins cut from 1.75 mm filament (8 pieces, 10 mm long) and are glued.

part = "assembled";
$fn  = 72;

pin_d   = 1.95;   // hole for 1.75 mm filament pins
pin_len = 5;      // depth each side
clear   = 0.25;   // slot clearance per side for the struts

// ---------------------------------------------------------------- command hull
// A flattened delta wing pointing forward, with a bridge dome, a dorsal
// ridge and two sensor blisters. It sits low on the spine on a fairing.
module command_solid() {
    hull() {
        scale([38, 26, 7]) sphere(1);                                  // thick core
        translate([52, 0, 0])  scale([1, 1, 0.5]) sphere(3);           // nose
        for (s = [-1, 1])
            translate([-40, s * 46, 0]) scale([1.6, 1, 0.45]) sphere(4); // wing tips
        translate([-48, 0, 0]) scale([1, 1.6, 0.4]) sphere(8);         // aft edge
    }
    translate([4, 0, 5]) scale([1, 1, 0.55]) sphere(10);              // bridge dome
    translate([4, 0, 10]) cylinder(h = 2.2, r1 = 3.5, r2 = 2.4);      // bridge cap
    hull() {                                                           // dorsal ridge
        translate([12, 0, 6.5]) sphere(2);
        translate([46, 0, 1.2]) sphere(1);
    }
    for (s = [-1, 1])                                                  // sensor blisters
        translate([-22, s * 28, 2.6]) scale([1.6, 1, 0.5]) sphere(3);
}

peg_x = -20;
module command_pin_holes() {
    for (p = [[20, 0], [-8, 11], [-8, -11]])
        translate([p[0], p[1], -4]) cylinder(h = 8, d = pin_d, $fn = 24);
}
module neck_socket() {
    translate([peg_x, 0, -14]) cylinder(h = 12, d = 5.5, $fn = 32);
}
module command_hull() {
    difference() { command_solid(); command_pin_holes(); neck_socket(); }
}

// ---------------------------------------------------------------- body (spine)
body_z = -16;
module body_core() {
    hull() {
        translate([12, 0, body_z]) sphere(9);
        translate([-118, 0, body_z]) scale([1, 1.2, 0.9]) sphere(11);
        translate([-132, 0, body_z]) scale([1, 1, 0.8]) sphere(6);
    }
}
module fairing() {   // joins the delta to the spine
    hull() {
        translate([0, 0, -5])   scale([20, 6, 4]) sphere(1);
        translate([-42, 0, -10]) scale([22, 8, 5]) sphere(1);
    }
}
module fin() {   // swept dorsal fin on the aft spine
    rotate([90, 0, 0]) linear_extrude(height = 4, center = true)
        polygon([[-92, -9], [-126, -9], [-146, 10], [-134, 10]]);
}
module deflector() {   // ring and dish on the spine's bow
    translate([20.5, 0, body_z]) rotate([0, 90, 0]) {
        rotate_extrude() translate([5.5, 0]) circle(1.4, $fn = 24);
        translate([0, 0, -1.2]) cylinder(h = 1.6, r = 4.8);
    }
}
module neck_peg() {
    translate([peg_x, 0, -13]) cylinder(h = 10, d = 5, $fn = 32);
}
module body_pin_holes() {
    for (x = [-40, -108])
        translate([x, 0, body_z]) rotate([90, 0, 0])
            cylinder(h = 2 * pin_len, d = pin_d, center = true, $fn = 24);
}
module body() {
    difference() {
        union() {
            difference() {
                union() { body_core(); fairing(); fin(); deflector(); }
                command_solid();          // fairing meets the command hull flush
            }
            intersection() { neck_peg(); below(-1); }
        }
        body_pin_holes();
        strut_slots();
    }
}

// ---------------------------------------------------------------- struts
// Flat swept plates running down and outward from the spine to the nacelles.
strut_root = [4, -19];    // (y, z) inside the spine
strut_tip  = [44, -36];   // (y, z) at the nacelle axis
strut_x0   = -112;
strut_t    = 3;
sd = strut_tip - strut_root;
strut_len = norm(sd);
strut_a   = atan2(sd[1], sd[0]);

module strut_2d() {
    polygon([[0, 0], [strut_len, -6], [strut_len, 16], [0, 22]]);
}
// place the flat plate (u along the strut, v along x) into the ship
module strut_place(side = 1) {
    ca = cos(strut_a); sa = sin(strut_a);
    mirror([0, side < 0 ? 1 : 0, 0])
        translate([strut_x0, strut_root[0], strut_root[1]])
            multmatrix([[0, 1, 0, 0], [ca, 0, sa, 0], [sa, 0, -ca, 0], [0, 0, 0, 1]])
                children();
}
module strut() { linear_extrude(height = strut_t, center = true) strut_2d(); }
module strut_slots() {
    for (s = [-1, 1]) strut_place(s)
        linear_extrude(height = strut_t + 2 * clear, center = true)
            offset(delta = clear) strut_2d();
}

// ---------------------------------------------------------------- nacelles
// Slung below the spine: pointed intake, three grooves, flared exhaust.
nac_y = 44; nac_z = -36; nac_r = 7;
module nacelle_solid() {
    translate([0, nac_y, nac_z]) rotate([0, 90, 0]) {
        difference() {
            union() {
                hull() {
                    translate([0, 0, -72]) cylinder(h = 0.1, r = nac_r);
                    translate([0, 0, -155]) cylinder(h = 0.1, r = nac_r);
                    translate([0, 0, -64]) scale([1, 1, 1.8]) sphere(4);
                }
                translate([0, 0, -165]) cylinder(h = 10, r1 = 8.5, r2 = nac_r); // exhaust flare
                translate([0, 0, -70]) cylinder(h = 3, r = nac_r + 0.6);        // intake collar
            }
            for (x = [-88, -96, -104])                                         // grooves
                translate([0, 0, x]) rotate_extrude() translate([nac_r + 0.3, 0])
                    circle(0.8, $fn = 16);
            translate([0, 0, -166]) cylinder(h = 4, r = 5.5);                  // exhaust recess
        }
    }
    // small outboard fin on top of the exhaust end
    translate([-150, nac_y, nac_z + 5]) rotate([90, 0, 0])
        linear_extrude(height = 2.4, center = true)
            polygon([[0, 0], [-14, 0], [-18, 8], [-10, 8]]);
}
module nacelle_pin_holes() {
    for (x = [-80, -140])
        translate([x, nac_y, nac_z - pin_len]) cylinder(h = 2 * pin_len, d = pin_d, $fn = 24);
}
module nacelle() {   // port nacelle; the starboard one is its mirror
    difference() { nacelle_solid(); nacelle_pin_holes(); strut_slots(); }
}

// ---------------------------------------------------------------- cuts
big = 400;
module above(z) { translate([-big / 2, -big / 2, z]) cube([big, big, big]); }
module below(z) { translate([-big / 2, -big / 2, z - big]) cube([big, big, big]); }
module port_side() { translate([-big / 2, 0, -big / 2]) cube([big, big, big]); }
module stbd_side() { translate([-big / 2, -big, -big / 2]) cube([big, big, big]); }

// Print-ready parts, each lying on its flat face at z = 0.
module p_command_top()    { intersection() { command_hull(); above(0); } }
module p_command_bottom() { rotate([180, 0, 0]) intersection() { command_hull(); below(0); } }
module p_body_left()      { translate([0, 0, 0]) rotate([90, 0, 0]) intersection() { body(); port_side(); } }
module p_body_right()     { rotate([-90, 0, 0]) intersection() { body(); stbd_side(); } }
module p_nacelle_top()    { translate([0, 0, -nac_z]) intersection() { nacelle(); above(nac_z); } }
module p_nacelle_bottom() { rotate([180, 0, 0]) translate([0, 0, -nac_z]) intersection() { nacelle(); below(nac_z); } }
module p_strut()          { translate([0, 0, strut_t / 2]) strut(); }

module assembled() {
    color("Gainsboro") command_hull();
    color("Silver") body();
    for (s = [0, 1]) mirror([0, s, 0]) {
        color("LightSteelBlue") nacelle();
        color("DarkGray") strut_place(1) strut();
    }
}

module plate() {
    translate([0, 0, 0])      p_command_top();
    translate([0, 95, 0])     p_command_bottom();
    translate([110, 140, 0])  p_body_left();
    translate([110, 215, 0])  p_body_right();
    translate([200, -60, 0])  p_nacelle_top();
    translate([200, -25, 0])  mirror([0, 1, 0]) p_nacelle_top();
    translate([200, 0, 0])    p_nacelle_bottom();
    translate([200, 35, 0])   mirror([0, 1, 0]) p_nacelle_bottom();
    translate([-40, -70, 0])  p_strut();
    translate([-40, -100, 0]) p_strut();
}

if (part == "assembled")      assembled();
else if (part == "plate")     plate();
else if (part == "command_top")    p_command_top();
else if (part == "command_bottom") p_command_bottom();
else if (part == "body_left")      p_body_left();
else if (part == "body_right")     p_body_right();
else if (part == "nacelle_top")    p_nacelle_top();
else if (part == "nacelle_bottom") p_nacelle_bottom();
else if (part == "strut")          p_strut();
