// 已開放的世界。這個檔只由負責合併的人修改；製作中的世界用網址 ?dev=<編號> 測試，不必登記。
export const WORLDS = {
  1: { dir: 'worlds/w01/', load: () => import('./w01/world.js') },
  2: { dir: 'worlds/w02/', load: () => import('./w02/world.js') },
  3: { dir: 'worlds/w03/', load: () => import('./w03/world.js') },
  4: { dir: 'worlds/w04/', load: () => import('./w04/world.js') },
  6: { dir: 'worlds/w06/', load: () => import('./w06/world.js') },
  7: { dir: 'worlds/w07/', load: () => import('./w07/world.js') },
  8: { dir: 'assets/', load: () => import('../w8.js') },
  9: { dir: 'worlds/w09/', load: () => import('./w09/world.js') },
};
// ?dev=1 開啟 worlds/w01；?dev=1:_example 用 worlds/_example 充當第 1 世界
export function devWorld(q) { if (!q) return null; const [n, f] = q.split(':'), dir = `worlds/${f || 'w' + n.padStart(2, '0')}/`; return +n > 0 && /^[\w-]+(:[\w-]+)?$/.test(q) ? [+n, { dir, load: () => import(`../${dir}world.js`) }] : null; }
