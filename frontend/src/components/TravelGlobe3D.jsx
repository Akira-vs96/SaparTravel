import React, { useEffect, useRef, useState } from "react";
import * as THREE from "three";

const HUB = { name: "Almaty", lat: 43.222, lon: 76.8512 };

const ROUTES = [
  { slug: "georgia", name: "Tbilisi", lat: 41.7151, lon: 44.8271 },
  { slug: "japan", name: "Kyoto", lat: 35.0116, lon: 135.7681 },
  { slug: "indonesia", name: "Bali", lat: -8.4095, lon: 115.1889 },
  { slug: "italy", name: "Tuscany", lat: 43.7711, lon: 11.2486 },
  { slug: "iceland", name: "Reykjavik", lat: 64.1466, lon: -21.9426 },
  { slug: "turkey", name: "Cappadocia", lat: 38.6431, lon: 34.8289 },
  { slug: "thailand", name: "Chiang Mai", lat: 18.7883, lon: 98.9853 },
  { slug: "morocco", name: "Marrakech", lat: 31.6295, lon: -7.9811 },
  { slug: "france", name: "Provence", lat: 43.9493, lon: 4.8055 },
  { slug: "peru", name: "Cusco", lat: -13.5319, lon: -71.9675 },
  { slug: "india", name: "Jaipur", lat: 26.9124, lon: 75.7873 },
  { slug: "usa", name: "Utah", lat: 38.5733, lon: -109.5498 },
];

function latLonToVec3(lat, lon, radius) {
  const phi = (90 - lat) * (Math.PI / 180);
  const theta = (lon + 180) * (Math.PI / 180);
  const x = -radius * Math.sin(phi) * Math.cos(theta);
  const z = radius * Math.sin(phi) * Math.sin(theta);
  const y = radius * Math.cos(phi);
  return new THREE.Vector3(x, y, z);
}

export default function TravelGlobe3D({ className = "" }) {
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
        powerPreference: "high-performance",
      });
    } catch {
      setWebglFailed(true);
      return;
    }

    const scene = new THREE.Scene();
    const width = container.clientWidth || 560;
    const height = container.clientHeight || 520;
    const camera = new THREE.PerspectiveCamera(42, width / height, 0.1, 100);
    camera.position.set(0, 0.35, 5.2);

    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(width, height);
    renderer.setClearColor(0x000000, 0);
    container.appendChild(renderer.domElement);

    const globeGroup = new THREE.Group();
    // Tilt so Eurasia & Kazakhstan face the viewer initially
    globeGroup.rotation.y = -2.25;
    globeGroup.rotation.x = 0.38;
    scene.add(globeGroup);

    const radius = 1.72;

    // 1. Deep midnight navy core sphere
    const coreGeo = new THREE.SphereGeometry(radius * 0.992, 48, 48);
    const coreMat = new THREE.MeshPhongMaterial({
      color: 0x0a1f36,
      emissive: 0x051121,
      specular: 0x38bdf8,
      shininess: 26,
      transparent: true,
      opacity: 0.95,
    });
    globeGroup.add(new THREE.Mesh(coreGeo, coreMat));

    // 2. Wireframe geodesic meridian/parallel grid
    const gridGeo = new THREE.SphereGeometry(radius, 32, 20);
    const gridMat = new THREE.MeshBasicMaterial({
      color: 0x38bdf8,
      wireframe: true,
      transparent: true,
      opacity: 0.14,
    });
    globeGroup.add(new THREE.Mesh(gridGeo, gridMat));

    // 3. Fibonacci point cloud shell (stylized digital Earth surface)
    const dotCount = 1300;
    const dotPositions = new Float32Array(dotCount * 3);
    const dotColors = new Float32Array(dotCount * 3);
    const tealColor = new THREE.Color(0x38bdf8);
    const goldColor = new THREE.Color(0xeab308);
    const goldenAngle = Math.PI * (3 - Math.sqrt(5));
    for (let i = 0; i < dotCount; i++) {
      const y = 1 - (i / (dotCount - 1)) * 2;
      const r = Math.sqrt(1 - y * y);
      const theta = goldenAngle * i;
      const x = Math.cos(theta) * r;
      const z = Math.sin(theta) * r;
      const scale = radius * 1.006;
      dotPositions[i * 3] = x * scale;
      dotPositions[i * 3 + 1] = y * scale;
      dotPositions[i * 3 + 2] = z * scale;
      const mix = (Math.sin(x * 4.1 + z * 3.2) + Math.cos(y * 5.0)) * 0.5;
      const c = mix > 0.35 ? goldColor : tealColor;
      dotColors[i * 3] = c.r;
      dotColors[i * 3 + 1] = c.g;
      dotColors[i * 3 + 2] = c.b;
    }
    const dotGeo = new THREE.BufferGeometry();
    dotGeo.setAttribute("position", new THREE.BufferAttribute(dotPositions, 3));
    dotGeo.setAttribute("color", new THREE.BufferAttribute(dotColors, 3));
    const dotMat = new THREE.PointsMaterial({
      size: 0.028,
      vertexColors: true,
      transparent: true,
      opacity: 0.72,
    });
    globeGroup.add(new THREE.Points(dotGeo, dotMat));

    // 4. Outer atmospheric glow halo
    const haloGeo = new THREE.SphereGeometry(radius * 1.11, 40, 40);
    const haloMat = new THREE.MeshBasicMaterial({
      color: 0x14b8a6,
      transparent: true,
      opacity: 0.08,
      side: THREE.BackSide,
    });
    globeGroup.add(new THREE.Mesh(haloGeo, haloMat));

    // 5. Orbital ring
    const ringGeo = new THREE.TorusGeometry(radius * 1.24, 0.006, 12, 96);
    const ringMat = new THREE.MeshBasicMaterial({
      color: 0xeab354,
      transparent: true,
      opacity: 0.28,
    });
    const ring = new THREE.Mesh(ringGeo, ringMat);
    ring.rotation.x = Math.PI * 0.42;
    ring.rotation.y = 0.25;
    globeGroup.add(ring);

    // 6. Almaty Hub marker + pulsing ring
    const hubVec = latLonToVec3(HUB.lat, HUB.lon, radius * 1.018);
    const hubGeo = new THREE.SphereGeometry(0.055, 16, 16);
    const hubMat = new THREE.MeshBasicMaterial({ color: 0xf59e0b });
    const hubMesh = new THREE.Mesh(hubGeo, hubMat);
    hubMesh.position.copy(hubVec);
    globeGroup.add(hubMesh);

    const pulseGeo = new THREE.RingGeometry(0.07, 0.11, 24);
    const pulseMat = new THREE.MeshBasicMaterial({
      color: 0xfbbf24,
      side: THREE.DoubleSide,
      transparent: true,
      opacity: 0.85,
    });
    const pulseMesh = new THREE.Mesh(pulseGeo, pulseMat);
    pulseMesh.position.copy(hubVec.clone().multiplyScalar(1.005));
    pulseMesh.lookAt(hubVec.clone().multiplyScalar(2));
    globeGroup.add(pulseMesh);

    // 7. Curved flight arcs + animated traveler sparks
    const flyers = [];
    const arcGeometries = [];
    const arcMaterials = [];
    const markerGeo = new THREE.SphereGeometry(0.032, 12, 12);
    const markerMat = new THREE.MeshBasicMaterial({ color: 0x38bdf8 });
    const sparkGeo = new THREE.SphereGeometry(0.028, 10, 10);
    const sparkMat = new THREE.MeshBasicMaterial({ color: 0xfde68a });

    ROUTES.forEach((route, idx) => {
      const destVec = latLonToVec3(route.lat, route.lon, radius * 1.014);
      const marker = new THREE.Mesh(markerGeo, markerMat);
      marker.position.copy(destVec);
      globeGroup.add(marker);

      const mid = hubVec.clone().add(destVec).multiplyScalar(0.5);
      const dist = hubVec.distanceTo(destVec);
      mid.normalize().multiplyScalar(radius + Math.min(0.68, dist * 0.28 + 0.18));

      const curve = new THREE.QuadraticBezierCurve3(hubVec, mid, destVec);
      const points = curve.getPoints(44);
      const lineGeo = new THREE.BufferGeometry().setFromPoints(points);
      const lineMat = new THREE.LineBasicMaterial({
        color: idx % 2 === 0 ? 0xf59e0b : 0x2dd4bf,
        transparent: true,
        opacity: 0.55,
      });
      arcGeometries.push(lineGeo);
      arcMaterials.push(lineMat);
      globeGroup.add(new THREE.Line(lineGeo, lineMat));

      const spark = new THREE.Mesh(sparkGeo, sparkMat);
      globeGroup.add(spark);
      flyers.push({
        curve,
        mesh: spark,
        t: (idx / ROUTES.length) % 1,
        speed: 0.14 + (idx % 4) * 0.025,
      });
    });

    // 8. Ambient background stars
    const starCount = 260;
    const starPos = new Float32Array(starCount * 3);
    for (let i = 0; i < starCount; i++) {
      starPos[i * 3] = (Math.random() - 0.5) * 14;
      starPos[i * 3 + 1] = (Math.random() - 0.5) * 10;
      starPos[i * 3 + 2] = -2 - Math.random() * 6;
    }
    const starGeo = new THREE.BufferGeometry();
    starGeo.setAttribute("position", new THREE.BufferAttribute(starPos, 3));
    const starMat = new THREE.PointsMaterial({
      color: 0xe2f8f5,
      size: 0.032,
      transparent: true,
      opacity: 0.55,
    });
    scene.add(new THREE.Points(starGeo, starMat));

    // Lighting
    scene.add(new THREE.AmbientLight(0xd8f3f0, 0.9));
    const keyLight = new THREE.DirectionalLight(0xfff1d6, 1.45);
    keyLight.position.set(4, 3, 5);
    scene.add(keyLight);
    const rimLight = new THREE.DirectionalLight(0x14b8a6, 1.1);
    rimLight.position.set(-4, -2, -3);
    scene.add(rimLight);

    // Interactive pointer drag & hover parallax
    let isDragging = false;
    let prevX = 0;
    let prevY = 0;
    let velX = 0;
    let velY = 0;

    const onPointerDown = (e) => {
      isDragging = true;
      prevX = e.clientX;
      prevY = e.clientY;
    };
    const onPointerMove = (e) => {
      if (!isDragging) return;
      const dx = e.clientX - prevX;
      const dy = e.clientY - prevY;
      velY = dx * 0.0055;
      velX = dy * 0.004;
      globeGroup.rotation.y += velY;
      globeGroup.rotation.x = Math.max(-0.85, Math.min(0.95, globeGroup.rotation.x + velX));
      prevX = e.clientX;
      prevY = e.clientY;
    };
    const onPointerUp = () => {
      isDragging = false;
    };

    const dom = renderer.domElement;
    dom.addEventListener("pointerdown", onPointerDown);
    window.addEventListener("pointermove", onPointerMove);
    window.addEventListener("pointerup", onPointerUp);
    window.addEventListener("pointercancel", onPointerUp);

    let rafId = 0;
    let isVisible = true;
    let isTabActive = !document.hidden;
    let contextLost = false;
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
      const h = Math.max(240, entry.contentRect.height);
      camera.aspect = w / h;
      camera.updateProjectionMatrix();
      renderer.setSize(w, h);
    });
    resizeObserver.observe(container);

    const renderFrame = () => {
      if (contextLost) return;
      const dt = Math.min(clock.getDelta(), 0.05);
      const elapsed = clock.elapsedTime;

      if (!reducedMotion) {
        if (!isDragging) {
          globeGroup.rotation.y += 0.0028 + velY * 0.92;
          velY *= 0.92;
          velX *= 0.92;
        }
        ring.rotation.z = elapsed * 0.12;
        const pulseScale = 1 + 0.55 * ((elapsed * 0.9) % 1);
        pulseMesh.scale.set(pulseScale, pulseScale, 1);
        pulseMat.opacity = Math.max(0.08, 0.85 * (1 - ((elapsed * 0.9) % 1)));

        flyers.forEach((f) => {
          f.t = (f.t + dt * f.speed) % 1;
          f.curve.getPoint(f.t, f.mesh.position);
        });
      }

      renderer.render(scene, camera);
      if (!reducedMotion && isVisible && isTabActive && !contextLost) {
        rafId = requestAnimationFrame(renderFrame);
      } else {
        rafId = 0;
      }
    };

    const syncPlayback = () => {
      if (reducedMotion || contextLost) return;
      if (isVisible && isTabActive) {
        if (!rafId) {
          clock.getDelta();
          rafId = requestAnimationFrame(renderFrame);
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

    renderFrame();

    return () => {
      stopLoop();
      visibilityObserver.disconnect();
      document.removeEventListener("visibilitychange", onVisibilityChange);
      resizeObserver.disconnect();
      dom.removeEventListener("webglcontextlost", onContextLost);
      dom.removeEventListener("pointerdown", onPointerDown);
      window.removeEventListener("pointermove", onPointerMove);
      window.removeEventListener("pointerup", onPointerUp);
      window.removeEventListener("pointercancel", onPointerUp);
      coreGeo.dispose();
      coreMat.dispose();
      gridGeo.dispose();
      gridMat.dispose();
      dotGeo.dispose();
      dotMat.dispose();
      haloGeo.dispose();
      haloMat.dispose();
      ringGeo.dispose();
      ringMat.dispose();
      hubGeo.dispose();
      hubMat.dispose();
      pulseGeo.dispose();
      pulseMat.dispose();
      markerGeo.dispose();
      markerMat.dispose();
      sparkGeo.dispose();
      sparkMat.dispose();
      starGeo.dispose();
      starMat.dispose();
      arcGeometries.forEach((g) => g.dispose());
      arcMaterials.forEach((m) => m.dispose());
      scene.clear();
      renderer.dispose();
      if (dom.parentNode === container) {
        container.removeChild(dom);
      }
    };
  }, []);

  if (webglFailed) {
    return (
      <div className={`globe-fallback ${className}`} aria-hidden="true">
        <div className="globe-fallback-orb" />
      </div>
    );
  }

  return (
    <div
      ref={mountRef}
      className={`travel-globe-3d ${className}`}
      aria-hidden="true"
      title="Interactive 3D Travel Globe — drag to rotate"
    />
  );
}
