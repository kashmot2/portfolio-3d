import * as THREE from 'three';
import { PLANET_RADIUS, sphericalToCartesian } from './planet';

/**
 * One placeholder NPC (cylinder) on the surface. Replace with a proper
 * model or low-poly character later.
 */
export function createNpcs(): THREE.Group {
  const group = new THREE.Group();
  const pos = sphericalToCartesian(PLANET_RADIUS, 2.5, 1.1);

  const geometry = new THREE.CylinderGeometry(0.2, 0.22, 0.7, 6);
  const material = new THREE.MeshStandardMaterial({
    color: 0x8b7355,
    flatShading: true,
  });
  const mesh = new THREE.Mesh(geometry, material);
  const normal = pos.clone().normalize();
  mesh.position.copy(pos).add(normal.clone().multiplyScalar(0.35));
  mesh.quaternion.setFromUnitVectors(
    new THREE.Vector3(0, 1, 0),
    normal
  );
  group.add(mesh);

  return group;
}
