// Stages files from this branch onto GitHub's web upload page, keeping their folders.
//
// Run in the Eckartig Chrome (signed in to GitHub as chloemn07), on
//   https://github.com/chloemn07/stitch-together-haven/upload/main/public
// with SHA set to the commit on claude/project-thread-7a96tb that holds public/, and LIST set to
// the files for this commit. GitHub takes at most 100 files per web upload, so the library goes
// in two commits: first everything under free-crochet-patterns/img/ (so no page ever shows a
// missing image), then the 31 pages and sitemap-patterns.xml.
//
// After staging, wait for every file to finish uploading, pick "Commit directly to the main
// branch", and commit.

async function stage(SHA, LIST) {
  const BASE = `https://raw.githubusercontent.com/tigheckard/ai-course/${SHA}/ccc-patterns-library/public/`;
  const fa = document.querySelector('file-attachment[directory]') || document.querySelector('file-attachment');
  if (!fa) throw new Error('no file-attachment element on this page');

  // GitHub's Attachment class isn't exported; catch it from a throwaway attach and cancel that one.
  let AttCls = null;
  const grab = (e) => {
    const a = e.detail && e.detail.attachments && e.detail.attachments[0];
    if (a && !AttCls) AttCls = a.constructor;
    e.preventDefault();
    e.stopImmediatePropagation();
  };
  document.addEventListener('file-attachment-accept', grab, true);
  const dt = new DataTransfer();
  dt.items.add(new File(['x'], 'probe.txt', { type: 'text/plain' }));
  await fa.attach(dt);
  document.removeEventListener('file-attachment-accept', grab, true);
  if (!AttCls) throw new Error('could not get the Attachment class');

  const atts = [];
  for (const rel of LIST) {
    const r = await fetch(BASE + rel);
    if (!r.ok) throw new Error(`${r.status} for ${rel}`);
    const blob = await r.blob();
    const slash = rel.lastIndexOf('/');
    const dir = slash >= 0 ? rel.slice(0, slash) : '';
    const name = rel.slice(slash + 1);
    const type = name.endsWith('.html') ? 'text/html' : name.endsWith('.xml') ? 'application/xml'
      : name.endsWith('.webp') ? 'image/webp' : name.endsWith('.jpg') ? 'image/jpeg' : blob.type;
    atts.push(new AttCls(new File([blob], name, { type }), dir));
  }
  await fa.attach(atts);
  return `staged ${atts.length} files`;
}
