import * as THREE from 'three';
import {
  ORBIT_RADIUS,
  getTangentBasis,
} from '../world/planet';

const MOVE_SPEED = 2.5;
const TURN_SPEED = 1.8;
const MOUSE_SENSITIVITY = 0.002;
const CAM_BACK = 25.5;
const CAM_UP = 4;
const LOOK_AHEAD = 0.5;

export interface Controls {
  update(delta: number): void;
  getPlayerPosition(): THREE.Vector3;
}

export function createControls(
  camera: THREE.PerspectiveCamera,
  canvas: HTMLCanvasElement
): Controls {
  const position = new THREE.Vector3(ORBIT_RADIUS, 0, 0);
  let yaw = 0;

  const keys = { w: false, a: false, s: false, d: false };

  function onKeyDown(e: KeyboardEvent): void {
    const k = e.key.toLowerCase();
    if (k === 'w') keys.w = true;
    if (k === 'a') keys.a = true;
    if (k === 's') keys.s = true;
    if (k === 'd') keys.d = true;
    if (keys.w || keys.a || keys.s || keys.d) e.preventDefault();
  }

  function onKeyUp(e: KeyboardEvent): void {
    const k = e.key.toLowerCase();
    if (k === 'w') keys.w = false;
    if (k === 'a') keys.a = false;
    if (k === 's') keys.s = false;
    if (k === 'd') keys.d = false;
  }

  function onPointerDown(): void {
    if (document.pointerLockElement !== canvas) {
      canvas.requestPointerLock();
    }
  }

  function onMouseMove(e: MouseEvent): void {
    if (document.pointerLockElement === canvas) {
      yaw -= e.movementX * MOUSE_SENSITIVITY;
    }
  }

  function onLockChange(): void {
    const hint = document.getElementById('controls-hint');
    if (document.pointerLockElement === canvas && hint) {
      hint.classList.add('hidden');
    }
  }

  canvas.addEventListener('click', onPointerDown);
  canvas.addEventListener('mousemove', onMouseMove);
  document.addEventListener('pointerlockchange', onLockChange);
  window.addEventListener('keydown', onKeyDown);
  window.addEventListener('keyup', onKeyUp);

  return {
    update(delta: number) {
      const { normal, forward } = getTangentBasis(position, yaw);

      if (keys.w) {
        position.addScaledVector(forward, MOVE_SPEED * delta);
        position.normalize().multiplyScalar(ORBIT_RADIUS);
        // Prevent getting too close to poles (gimbal lock)
        const yClamp = 0.85;
        if (Math.abs(position.y) > ORBIT_RADIUS * yClamp) {
          position.y = Math.sign(position.y) * ORBIT_RADIUS * yClamp;
          position.normalize().multiplyScalar(ORBIT_RADIUS);
        }
      }
      if (keys.s) {
        position.addScaledVector(forward, -MOVE_SPEED * delta);
        position.normalize().multiplyScalar(ORBIT_RADIUS);
        // Prevent getting too close to poles (gimbal lock)
        const yClamp = 0.85;
        if (Math.abs(position.y) > ORBIT_RADIUS * yClamp) {
          position.y = Math.sign(position.y) * ORBIT_RADIUS * yClamp;
          position.normalize().multiplyScalar(ORBIT_RADIUS);
        }
      }
      if (keys.a) yaw -= TURN_SPEED * delta;
      if (keys.d) yaw += TURN_SPEED * delta;

      camera.position
        .copy(position)
        .addScaledVector(forward, -CAM_BACK)
        .addScaledVector(normal, CAM_UP);
      camera.up.copy(normal);
      const lookTarget = position.clone().addScaledVector(forward, LOOK_AHEAD);
      camera.lookAt(lookTarget);
    },
    getPlayerPosition: () => position,
  };
}
