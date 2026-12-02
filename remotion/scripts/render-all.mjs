// Usage: node scripts/render-all.mjs [id ...]  -> out/<id>.mp4 (+ out/<id>-sheet.png contact sheet via ffmpeg)
import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition} from '@remotion/renderer';
import fs from 'fs'; import path from 'path'; import {execSync} from 'child_process';
const root = path.resolve(new URL('..', import.meta.url).pathname);
const ids = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(`${root}/content`).filter(f => f.endsWith('.json')).map(f => f.replace('.json', ''));
const browserExecutable = process.env.CHROME_BIN || undefined;
const serveUrl = await bundle({entryPoint: `${root}/src/index.ts`, publicDir: `${root}/public`});
fs.mkdirSync(`${root}/out`, {recursive: true});
for (const id of ids) {
  const comp = await selectComposition({serveUrl, id: 'Short', inputProps: {id}, browserExecutable});
  await renderMedia({composition: comp, serveUrl, codec: 'h264', outputLocation: `${root}/out/${id}.mp4`, inputProps: {id}, browserExecutable,
    crf: 20, pixelFormat: 'yuv420p', chromiumOptions: {gl: 'swiftshader'}, concurrency: Number(process.env.CONC || 4), logLevel: 'warn'});
  execSync(`ffmpeg -y -v error -i ${root}/out/${id}.mp4 -vf "fps=1/2.2,scale=270:-1,tile=8x1" -frames:v 1 ${root}/out/${id}-sheet.png`);
  console.log('rendered', id);
}
