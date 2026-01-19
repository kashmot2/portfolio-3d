import * as THREE from 'three';

// ---------------------------------------------------------------------------
// Planet constants
// ---------------------------------------------------------------------------

export const PLANET_RADIUS = 5;
export const PLAYER_HEIGHT = 0.3;

/** Distance from planet center to player (camera) = surface + a bit above. */
export const ORBIT_RADIUS = PLANET_RADIUS + PLAYER_HEIGHT;

// ---------------------------------------------------------------------------
// Textures
// ---------------------------------------------------------------------------

const EARTH_DAYMAP_URL = new URL('../assets/earth_daymap_2k.jpg', import.meta.url).toString();
const EARTH_NORMAL_URL = new URL('../assets/earth_normal_2k.jpg', import.meta.url).toString();
const EARTH_SPECULAR_URL = new URL('../assets/earth_specular_2k.jpg', import.meta.url).toString();
const EARTH_HEIGHT_URL = new URL(
  '../assets/earth_bump_roughness_clouds_4k.jpg',
  import.meta.url
).toString();
const EARTH_CLOUDS_URL = new URL('../assets/earth_clouds_1k.png', import.meta.url).toString();

// ---------------------------------------------------------------------------
// Math: spherical “gravity” and orientation
//
// - Gravity: “down” = direction from player to planet center = -normal.
// - Normal: from planet center to player = position / |position|. Player is
//   at distance ORBIT_RADIUS, so position = ORBIT_RADIUS * normal.
// - Orientation: we keep the camera “upright” by setting camera.up = normal,
//   so “up” is away from the planet (you stand on the surface).
// - Movement: we move in the *tangent plane* (perpendicular to normal). 
//   “Forward” is a unit vector in that plane. We step:
//     position += forward * speed * dt
//   then re-project onto the sphere:
//     position = normalize(position) * ORBIT_RADIUS
//   so we stay at a constant height above the surface.
// - Tangent basis: we need “east” and “north” in the tangent plane.
//   - east = cross(worldUp, normal). If we’re at the pole (normal ≈ ±Y),
//     cross is ~0, so we fallback to cross((1,0,0), normal).
//   - north = cross(normal, east)  [right‑handed: normal × east = north]
//   - forward = cos(yaw)*east + sin(yaw)*north
//   yaw = 0 → east, 90° → north, etc.
// ---------------------------------------------------------------------------

/**
 * Normal (outward from planet center) at a point. For us, position is
 * always at distance ORBIT_RADIUS, so normal = normalize(position).
 */
export function getNormal(position: THREE.Vector3): THREE.Vector3 {
  return position.clone().normalize();
}

/**
 * Spherical to Cartesian: phi = 0 at +Y (north pole).
 * x = R sin(phi) cos(theta), y = R cos(phi), z = R sin(phi) sin(theta)
 */
export function sphericalToCartesian(
  R: number,
  theta: number,
  phi: number
): THREE.Vector3 {
  return new THREE.Vector3(
    R * Math.sin(phi) * Math.cos(theta),
    R * Math.cos(phi),
    R * Math.sin(phi) * Math.sin(theta)
  );
}

/**
 * Build tangent-plane basis at a point on the sphere.
 * - normal: outward (up for the player)
 * - east: cross(worldUp, normal) with pole fallback
 * - north: cross(normal, east)
 * - forward: cos(yaw)*east + sin(yaw)*north
 */
export function getTangentBasis(
  position: THREE.Vector3,
  yaw: number
): { normal: THREE.Vector3; forward: THREE.Vector3 } {
  const normal = getNormal(position);

  // Compute east: perpendicular to both world-up and normal
  let east = new THREE.Vector3(0, 1, 0).cross(normal);
  const eastLenSq = east.lengthSq();
  
  // If too close to pole (normal ≈ ±Y), use fallback
  if (eastLenSq < 0.01) {
    east = new THREE.Vector3(1, 0, 0).cross(normal);
    const fallbackLenSq = east.lengthSq();
    // If still too small, use another fallback
    if (fallbackLenSq < 0.01) {
      east = new THREE.Vector3(0, 0, 1).cross(normal);
    }
  }
  
  // Normalize east, ensuring it's valid
  if (east.lengthSq() < 0.0001) {
    // Last resort: use a fixed east direction
    east.set(1, 0, 0);
    if (Math.abs(normal.x) > 0.9) {
      east.set(0, 0, 1);
    }
  }
  east.normalize();

  // North is perpendicular to both normal and east
  const north = new THREE.Vector3().crossVectors(normal, east).normalize();
  
  // Compute forward in the tangent plane
  const forward = new THREE.Vector3()
    .addScaledVector(east, Math.cos(yaw))
    .addScaledVector(north, Math.sin(yaw));
  
  // Ensure forward is valid and normalized
  const forwardLen = forward.length();
  if (forwardLen < 0.0001) {
    // Fallback: use east if forward is degenerate
    forward.copy(east);
  } else {
    forward.normalize();
  }

  return { normal, forward };
}

/**
 * Creates the planet group (earth + clouds). Used by main.
 */
export function createPlanet(): { group: THREE.Group; clouds: THREE.Mesh } {
  const loader = new THREE.TextureLoader();

  const dayMap = loader.load(EARTH_DAYMAP_URL);
  dayMap.colorSpace = THREE.SRGBColorSpace;
  dayMap.wrapS = THREE.RepeatWrapping;
  dayMap.wrapT = THREE.RepeatWrapping;

  const normalMap = loader.load(EARTH_NORMAL_URL);
  normalMap.wrapS = THREE.RepeatWrapping;
  normalMap.wrapT = THREE.RepeatWrapping;

  const specularMap = loader.load(EARTH_SPECULAR_URL);
  specularMap.wrapS = THREE.RepeatWrapping;
  specularMap.wrapT = THREE.RepeatWrapping;

  const heightMap = loader.load(EARTH_HEIGHT_URL);
  heightMap.wrapS = THREE.RepeatWrapping;
  heightMap.wrapT = THREE.RepeatWrapping;

  const cloudsMap = loader.load(EARTH_CLOUDS_URL);
  cloudsMap.colorSpace = THREE.SRGBColorSpace;
  cloudsMap.wrapS = THREE.RepeatWrapping;
  cloudsMap.wrapT = THREE.RepeatWrapping;

  const geometry = new THREE.SphereGeometry(PLANET_RADIUS, 128, 64);
  const material = new THREE.MeshStandardMaterial({
    map: dayMap,
    normalMap,
    normalScale: new THREE.Vector2(0.6, 0.6),
    displacementMap: heightMap,
    displacementScale: 0.2,
    displacementBias: -0.1,
    metalnessMap: specularMap,
    metalness: 0.2,
    roughness: 0.65,
  });

  const earth = new THREE.Mesh(geometry, material);
  earth.name = 'earth';

  const cloudsGeometry = new THREE.SphereGeometry(PLANET_RADIUS * 1.01, 128, 64);
  const cloudsMaterial = new THREE.MeshStandardMaterial({
    map: cloudsMap,
    transparent: true,
    opacity: 0.85,
    depthWrite: false,
  });
  const clouds = new THREE.Mesh(cloudsGeometry, cloudsMaterial);
  clouds.name = 'clouds';
  clouds.renderOrder = 1;

  const group = new THREE.Group();
  group.name = 'planet';
  group.add(earth, clouds);

  return { group, clouds };
}
