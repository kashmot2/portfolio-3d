import * as THREE from 'three';

export function createCamera(canvas: HTMLCanvasElement): THREE.PerspectiveCamera {
  const fov = 70;
  const aspect = canvas.clientWidth / canvas.clientHeight || 1;
  const near = 0.1;
  const far = 1000;
  const camera = new THREE.PerspectiveCamera(fov, aspect, near, far);
  camera.position.set(0, 2, 5);
  camera.lookAt(0, 0, 0);

  window.addEventListener('resize', () => {
    camera.aspect = canvas.clientWidth / canvas.clientHeight;
    camera.updateProjectionMatrix();
  });

  return camera;
}
