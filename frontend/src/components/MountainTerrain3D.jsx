import React, { useEffect, useRef, useState } from "react";
import * as THREE from "three";

export default function MountainTerrain3D({ className = "" }) {
  const mountRef = useRef(null);
  const [webglFailed, setWebglFailed] = useState(false);

  useEffect(() => {
    const container = mountRef.current;
    if (!container) return;

    const reducedMotion =
      typeof window !== "undefined" &&
      window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;

    let renderer;
    try {
      renderer = new THREE.WebGLRenderer({
        antialias: true,
        alpha: true,
        powerPreference: "low-power",
      });
    } catch {
      setWebglFailed(true);
      return;
    }

    const scene = new THREE.Scene();
    const width = container.clientWidth || 900;
    const height = container.clientHeight || 280;
    const camera = new THREE.PerspectiveCamera(48, width / height, 0.1, 100);
    camera.position.set(0, 2.7, 6.2);
    camera.lookAt(0, 0.2, 0);

    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.8));
    renderer.setSize(width, height);
    renderer.setClearColor(0x000000, 0);
    container.appendChild(renderer.domElement);

    const planeGeo = new THREE.PlaneGeometry(18, 9, 46, 26);
    planeGeo.rotateX(-Math.PI / 2.25);

    const pos = planeGeo.attributes.position;
    const baseY = new Float32Array(pos.count);
    const colors = new Float32Array(pos.count * 3);
    const lowColor = new THREE.Color(0x0f2942);
    const midColor = new THREE.Color(0x38bdf8);
    const peakColor = new THREE.Color(0xeab308);

    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i);
      const z = pos.getZ(i);
      const ridge =
        Math.sin(x * 0.52) * Math.cos(z * 0.45) * 1.15 +
        Math.sin(x * 1.15 + z * 0.8) * 0.38 +
        Math.cos(x * 0.28 - z * 0.6) * 0.55;
      const heightVal = Math.max(-0.4, ridge);
      pos.setY(i, heightVal);
      baseY[i] = heightVal;

      const t = Math.max(0, Math.min(1, (heightVal + 0.4) / 2.2));
      const c = t < 0.55
        ? lowColor.clone().lerp(midColor, t / 0.55)
        : midColor.clone().lerp(peakColor, (t - 0.55) / 0.45);
      colors[i * 3] = c.r;
      colors[i * 3 + 1] = c.g;
      colors[i * 3 + 2] = c.b;
    }
    planeGeo.setAttribute("color", new THREE.BufferAttribute(colors, 3));

    const wireMat = new THREE.MeshBasicMaterial({
      vertexColors: true,
      wireframe: true,
      transparent: true,
      opacity: 0.42,
    });
    const terrain = new THREE.Mesh(planeGeo, wireMat);
    terrain.position.y = -0.5;
    scene.add(terrain);

    let mouseX = 0;
    const onMove = (e) => {
      mouseX = (e.clientX / window.innerWidth - 0.5) * 0.6;
    };
    window.addEventListener("pointermove", onMove, { passive: true });

    const dom = renderer.domElement;
    let rafId = 0;
    let isVisible = true;
    let isTabActive = !document.hidden;
    let contextLost = false;
    let elapsed = 0;
    const clock = new THREE.Clock();

    const stopLoop = () => {
      if (rafId) {
        cancelAnimationFrame(rafId);
        rafId = 0;
      }
    };

    const onContextLost = (event) => {
      event.preventDefault();
      contextLost = true;
      stopLoop();
      setWebglFailed(true);
    };
    dom.addEventListener("webglcontextlost", onContextLost);

    const resizeObserver = new ResizeObserver((entries) => {
      const entry = entries[0];
      if (!entry || contextLost) return;
      const w = Math.max(240, entry.contentRect.width);
      const h = Math.max(120, entry.contentRect.height);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h);
    });
    resizeObserver.observe(container);

    const animate = () => {
      if (contextLost) return;
      const dt = Math.min(clock.getDelta(), 0.05);
      elapsed += dt;
      if (!reducedMotion) {
        const attr = planeGeo.attributes.position;
        for (let i = 0; i < attr.count; i++) {
          const x = attr.getX(i);
          const z = attr.getZ(i);
          attr.setY(i, baseY[i] + Math.sin(elapsed * 0.7 + x * 0.45 + z * 0.35) * 0.08);
        }
        attr.needsUpdate = true;
        camera.position.x += (mouseX - camera.position.x) * 0.03;
        camera.lookAt(0, 0.2, 0);
      }
      renderer.render(scene, camera);
      if (!reducedMotion && isVisible && isTabActive && !contextLost) {
        rafId = requestAnimationFrame(animate);
      } else {
        rafId = 0;
      }
    };

    const syncPlayback = () => {
      if (reducedMotion || contextLost) return;
      if (isVisible && isTabActive) {
        if (!rafId) {
          clock.getDelta();
          rafId = requestAnimationFrame(animate);
        }
      } else {
        stopLoop();
      }
    };

    const visibilityObserver = new IntersectionObserver(
      (entries) => {
        isVisible = entries.some((entry) => entry.isIntersecting);
        syncPlayback();
      },
      { threshold: 0.01 },
    );
    visibilityObserver.observe(container);

    const onVisibilityChange = () => {
      isTabActive = !document.hidden;
      syncPlayback();
    };
    document.addEventListener("visibilitychange", onVisibilityChange);

    animate();

    return () => {
      stopLoop();
      visibilityObserver.disconnect();
      document.removeEventListener("visibilitychange", onVisibilityChange);
      resizeObserver.disconnect();
      dom.removeEventListener("webglcontextlost", onContextLost);
      window.removeEventListener("pointermove", onMove);
      planeGeo.dispose();
      wireMat.dispose();
      scene.clear();
      renderer.dispose();
      if (dom.parentNode === container) {
        container.removeChild(dom);
      }
    };
  }, []);

  if (webglFailed) return null;

  return (
    <div
      ref={mountRef}
      className={`mountain-terrain-3d ${className}`}
      aria-hidden="true"
    />
  );
}
