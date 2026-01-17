import * as THREE from 'three';

const FOG_NEAR = 8;
const FOG_FAR = 28;

/**
 * Creates the main scene (lights + fog). Planet is added in main.
 * Phase 3: lo-fi fog; no postprocessing.
 */
export function createScene(): THREE.Scene {
  const scene = new THREE.Scene();

  scene.fog = new THREE.Fog(0xa8c8e8, FOG_NEAR, FOG_FAR);

  const light = new THREE.DirectionalLight(0xf5f0e8, 0.9);
  light.position.set(5, 10, 7);
  scene.add(light);
  scene.add(new THREE.AmbientLight(0x506080, 0.5));

  return scene;
}
