/**
 * Entry point: renderer, scene, planet, pickups, NPCs, camera, controls, HUD, loop.
 * Phase 4: pickups (letters), NPC placeholder, simple HUD.
 */
import { createRenderer } from './core/renderer';
import { createScene } from './core/scene';
import { createCamera } from './core/camera';
import { createControls } from './player/controls';
import { createPlanet } from './world/planet';
import { createPickups, updatePickups } from './world/pickups';
import { createNpcs } from './world/npcs';

function main(): void {
  const canvas = document.getElementById('canvas') as HTMLCanvasElement;
  if (!canvas) throw new Error('Canvas #canvas not found');

  const renderer = createRenderer(canvas);
  const scene = createScene();
  const { group: planet, clouds } = createPlanet();
  scene.add(planet);
  const pickups = createPickups();
  scene.add(pickups);
  scene.add(createNpcs());
  const camera = createCamera(canvas);
  const controls = createControls(camera, canvas);
  const hud = document.getElementById('hud');

  let collectedCount = 0;
  let last = performance.now();

  function tick(time: number): void {
    requestAnimationFrame(tick);
    const delta = Math.min((time - last) / 1000, 0.1);
    last = time;
    clouds.rotation.y += delta * 0.03;
    controls.update(delta);
    collectedCount += updatePickups(pickups, controls.getPlayerPosition());
    if (hud) hud.textContent = `Letters: ${collectedCount}`;
    renderer.render(scene, camera);
  }
  requestAnimationFrame(tick);
}

main();
