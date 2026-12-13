/* Mouse-driven pixel-grid distortion of a background texture (WebGL1, no library).
   The canvas is split into a coarse grid; each cell is pushed by the mouse speed
   nearby, then relaxes back. Usage:
   MurmureFX(canvas, { draw(ctx, w, h) {...}, grid: 34, radius: .14, strength: .9, relax: .92 }) */
(function () {
  window.MurmureFX = function (canvas, opts) {
    const o = Object.assign({ grid: 34, radius: 0.14, strength: 0.9, relax: 0.92, amount: 0.06 }, opts);
    const gl = canvas.getContext('webgl', { premultipliedAlpha: false, antialias: false });
    if (!gl) {                                   // no WebGL: draw the still image once
      const c2 = canvas.getContext('2d');
      const still = () => { const r = Math.min(devicePixelRatio || 1, 1.5), w = canvas.clientWidth, h = canvas.clientHeight;
        canvas.width = w * r; canvas.height = h * r; c2.setTransform(r, 0, 0, r, 0, 0); o.draw(c2, w, h); };
      (o.ready || Promise.resolve()).then(still); addEventListener('resize', still); return;
    }

    const vs = 'attribute vec2 p;varying vec2 v;void main(){v=p*.5+.5;gl_Position=vec4(p,0.,1.);}';
    const fs = [
      'precision mediump float;varying vec2 v;',
      'uniform sampler2D uTex,uData;uniform float uAmt,uTime;',
      'void main(){',
      ' vec4 d=texture2D(uData,v);',
      ' vec2 off=(d.rg-.5)*2.;',
      ' vec2 uv=v-off*uAmt;',
      ' vec3 c=texture2D(uTex,uv).rgb;',
      ' float s=length(off);',
      ' c+=vec3(.6,.3,.9)*s*.25;',            /* faint chromatic glow where the grid is pushed */
      ' float scan=.94+.06*sin(gl_FragCoord.y*1.6);',
      ' gl_FragColor=vec4(c*scan,1.);}'
    ].join('\n');
    function sh(t, s) { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); return x; }
    const pr = gl.createProgram();
    gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs));
    gl.linkProgram(pr); gl.useProgram(pr);
    const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(loc);
    gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);

    function tex(unit, filter) {
      const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, filter);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, filter);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      return t;
    }
    const imgTex = tex(0, gl.LINEAR), dataTex = tex(1, gl.NEAREST);
    gl.uniform1i(gl.getUniformLocation(pr, 'uTex'), 0);
    gl.uniform1i(gl.getUniformLocation(pr, 'uData'), 1);
    gl.uniform1f(gl.getUniformLocation(pr, 'uAmt'), o.amount);

    const N = o.grid, field = new Float32Array(N * N * 2), bytes = new Uint8Array(N * N * 4);
    const src = document.createElement('canvas'), sctx = src.getContext('2d');
    const m = { x: .5, y: .5, px: .5, py: .5, vx: 0, vy: 0 };

    let R = 1;
    function upload(time) {
      const w = canvas.clientWidth, h = canvas.clientHeight;
      sctx.setTransform(src.width / w, 0, 0, src.height / h, 0, 0);
      o.draw(sctx, w, h, time || 0);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, imgTex);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, src);
    }
    function paint() {
      R = Math.min(window.devicePixelRatio || 1, 1.5);
      const w = canvas.clientWidth, h = canvas.clientHeight;
      canvas.width = Math.round(w * R); canvas.height = Math.round(h * R);
      const ts = o.animate ? .5 : R;               // animated textures are redrawn every frame: draw them at half size
      src.width = Math.round(w * ts); src.height = Math.round(h * ts);
      upload(0);
      gl.viewport(0, 0, canvas.width, canvas.height);
    }
    function move(e) {
      const b = canvas.getBoundingClientRect();
      m.x = (e.clientX - b.left) / b.width; m.y = 1 - (e.clientY - b.top) / b.height;
    }
    window.addEventListener('pointermove', move, { passive: true });
    window.addEventListener('resize', paint);

    let fc = 0;
    function frame(now) {
      if (o.animate && (++fc & 1)) upload(now / 1000);
      m.vx = m.x - m.px; m.vy = m.y - m.py; m.px = m.x; m.py = m.y;
      const asp = canvas.clientWidth / Math.max(1, canvas.clientHeight), rad = o.radius;
      for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
        const k = (j * N + i) * 2;
        field[k] *= o.relax; field[k + 1] *= o.relax;
        const dx = ((i + .5) / N - m.x) * asp, dy = (j + .5) / N - m.y, d = Math.sqrt(dx * dx + dy * dy);
        if (d < rad) {
          const pw = Math.min(rad / Math.max(d, 1e-3), 6) * o.strength;
          field[k] += m.vx * pw * 6; field[k + 1] += m.vy * pw * 6;
        }
        const q = (j * N + i) * 4;
        bytes[q] = Math.max(0, Math.min(255, 128 + field[k] * 127));
        bytes[q + 1] = Math.max(0, Math.min(255, 128 + field[k + 1] * 127));
        bytes[q + 2] = 128; bytes[q + 3] = 255;
      }
      gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, dataTex);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, N, N, 0, gl.RGBA, gl.UNSIGNED_BYTE, bytes);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      requestAnimationFrame(frame);
    }
    const go = () => { paint(); requestAnimationFrame(frame); };
    (o.ready || Promise.resolve()).then(go);
  };
})();
