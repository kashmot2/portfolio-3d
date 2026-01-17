import * as THREE from 'three';
import { PLANET_RADIUS, sphericalToCartesian } from './planet';

const COLLECT_RADIUS = 1.4;

/** (theta, phi) on the sphere surface. */
const PICKUP_POSITIONS: [number, number][] = [
  [0.5, 1.0],
  [2.0, 1.2],
  [3.5, 0.9],
];

export function createPickups(): THREE.Group {
  const group = new THREE.Group();

  for (const [theta, phi] of PICKUP_POSITIONS) {
    const pos = sphericalToCartesian(PLANET_RADIUS, theta, phi);
    const geometry = new THREE.OctahedronGeometry(0.2);
    const material = new THREE.MeshStandardMaterial({
      color: 0xe8b84a,
      flatShading: true,
    });
    const mesh = new THREE.Mesh(geometry, material);
    mesh.position.copy(pos);
    group.add(mesh);
  }

  return group;
}

/**
 * Checks distance from player to each pickup; removes and returns count collected.
 */
export function updatePickups(
  group: THREE.Group,
  playerPosition: THREE.Vector3
): number {
  let collected = 0;
  const toRemove: THREE.Object3D[] = [];

  for (const child of group.children) {
    if (child instanceof THREE.Mesh && child.position.distanceTo(playerPosition) < COLLECT_RADIUS) {
      toRemove.push(child);
      collected++;
    }
  }

  toRemove.forEach((c) => group.remove(c));
  return collected;
}
