// Tempi della scheda grafica, passata per passata. Si accende col tasto T; spento non tocca nulla.
import { device, features } from './gpu.js';
export class Prof {
  constructor() { this.on = false; this.reset(); } reset() { this.sum = {}; this.n = 0; this.tot = 0; this.cpu = 0; this.cn = 0; }
  toggle() { this.on = !this.on; this.reset(); if (this.on && !this.qs && features['timestamp-query']) this.init(); }
  init() {
    const N = 96, me = this; this.qs = device.createQuerySet({ type: 'timestamp', count: N * 2 }); this.rb = device.createBuffer({ size: N * 16, usage: GPUBufferUsage.QUERY_RESOLVE | GPUBufferUsage.COPY_SRC }); this.mb = device.createBuffer({ size: N * 16, usage: GPUBufferUsage.MAP_READ | GPUBufferUsage.COPY_DST });
    for (const k of ['beginRenderPass', 'beginComputePass']) { const f = GPUCommandEncoder.prototype[k]; GPUCommandEncoder.prototype[k] = function (d = {}) { if (me.rec && me.i < N) { me.names[me.i] = d.label || k; d = { ...d, timestampWrites: { querySet: me.qs, beginningOfPassWriteIndex: me.i * 2, endOfPassWriteIndex: me.i * 2 + 1 } }; me.i++; } return f.call(this, d); }; }
  }
  begin() { this.rec = this.on && this.qs && !this.busy; this.i = 0; this.names = []; }
  end(cpu) {
    this.cpu += cpu; this.cn++; if (!this.rec) return; this.rec = false; const n = this.i, names = this.names; if (!n) return; const e = device.createCommandEncoder(); e.resolveQuerySet(this.qs, 0, n * 2, this.rb, 0); e.copyBufferToBuffer(this.rb, 0, this.mb, 0, n * 16); device.queue.submit([e.finish()]); this.busy = true;
    // le passate si accavallano: di ognuna conta quanto sposta la fine
    this.mb.mapAsync(1).then(() => { const t = new BigUint64Array(this.mb.getMappedRange().slice(0)); this.mb.unmap(); let lo = t[0]; for (let i = 0; i < n; i++) if (t[i * 2] < lo) lo = t[i * 2]; let at = lo; for (let i = 0; i < n; i++) { const e = t[i * 2 + 1]; if (e > at) { this.sum[names[i]] = (this.sum[names[i]] ?? 0) + Number(e - at) / 1e6; at = e; } } this.tot += Number(at - lo) / 1e6; this.n++; this.busy = false; }, () => { this.busy = false; });
  }
  text() { const n = Math.max(1, this.n), s = Object.entries(this.sum).sort((a, b) => b[1] - a[1]).map(([k, v]) => `${k} ${(v / n).toFixed(2)}`).join('  '); const r = `processore ${(this.cpu / Math.max(1, this.cn)).toFixed(1)} ms   scheda ${(this.tot / n).toFixed(1)} ms   ${s}`; if (this.n > 240) this.reset(); return r; }
}
