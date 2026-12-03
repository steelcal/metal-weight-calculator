// SteelCal deterministic weight formulas (same as python/steelcal_weights/weights.py).
// Dimensions in mm, density in kg/m3, results in kg per metre.
// Sharp-corner geometry for tubes and angles (no corner radius).
(function (root) {
  const DENSITY = {
    carbon_steel: 7850,
    galvanized_steel: 7850,
    stainless_304: 7930,
    stainless_316: 7980,
    aluminium: 2700,
  };

  function pos(dims) {
    for (const [k, v] of Object.entries(dims)) {
      if (!(typeof v === "number" && isFinite(v) && v > 0)) throw new Error(k + " must be greater than 0");
    }
  }
  function dens(m) {
    if (!(m in DENSITY)) throw new Error("Unknown material");
    return DENSITY[m];
  }
  const kgm = (areaMm2, m) => areaMm2 * 1e-6 * dens(m);

  const shapes = {
    round_pipe: { label: "Round pipe (MS / GI)", fields: ["od", "wall"],
      area: ({ od, wall }) => { if (2 * wall >= od) throw new Error("Wall too thick for diameter"); return Math.PI * (od - wall) * wall; } },
    square_tube: { label: "Square tube", fields: ["side", "wall"],
      area: ({ side, wall }) => { if (2 * wall >= side) throw new Error("Wall too thick for size"); return side * side - (side - 2 * wall) ** 2; } },
    rectangular_tube: { label: "Rectangular tube", fields: ["height", "width", "wall"],
      area: ({ height, width, wall }) => { if (2 * wall >= Math.min(height, width)) throw new Error("Wall too thick for size"); return height * width - (height - 2 * wall) * (width - 2 * wall); } },
    plate: { label: "Plate / sheet (width × thickness)", fields: ["width", "thickness"],
      area: ({ width, thickness }) => width * thickness },
    flat_bar: { label: "Flat bar", fields: ["width", "thickness"],
      area: ({ width, thickness }) => width * thickness },
    round_bar: { label: "Round bar", fields: ["diameter"],
      area: ({ diameter }) => Math.PI / 4 * diameter * diameter },
    square_bar: { label: "Square bar", fields: ["side"],
      area: ({ side }) => side * side },
    hex_bar: { label: "Hex bar (across flats)", fields: ["across_flats"],
      area: ({ across_flats }) => Math.sqrt(3) / 2 * across_flats * across_flats },
    angle: { label: "Angle (equal / unequal)", fields: ["leg_a", "leg_b", "thickness"],
      area: ({ leg_a, leg_b, thickness }) => { if (thickness >= Math.min(leg_a, leg_b)) throw new Error("Thickness too large for legs"); return thickness * (leg_a + leg_b - thickness); } },
  };

  function weightPerMetre(shape, dims, material) {
    const s = shapes[shape];
    if (!s) throw new Error("Unknown shape");
    const d = {};
    for (const f of s.fields) d[f] = dims[f];
    pos(d);
    return kgm(s.area(d), material);
  }

  const KG_PER_LB = 0.45359237;
  const api = { DENSITY, shapes, weightPerMetre, kgToLb: (kg) => kg / KG_PER_LB };
  if (typeof module !== "undefined") module.exports = api; else root.SteelCalWeights = api;
})(this);
