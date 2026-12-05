import React from 'react';
import {AbsoluteFill, interpolate, spring, useVideoConfig} from 'remotion';
import {Emoji} from './Emoji';
import {AMBER, NAVY, OFFWHITE} from './theme';

const pop = (f: number, fps: number, delay = 0) => spring({frame: f - delay, fps, config: {damping: 11, stiffness: 170}});
const typed = (text: string, f: number, start: number, cps = 32) => text.slice(0, Math.max(0, Math.floor(((f - start) / 30) * cps)));
const Center: React.FC<{y?: number; children: React.ReactNode}> = ({y = 480, children}) => (
  <AbsoluteFill style={{justifyContent: 'flex-start', alignItems: 'center'}}><div style={{position: 'absolute', top: y, transform: 'translateY(-50%)'}}>{children}</div></AbsoluteFill>
);

const HeroEmoji = ({code, f, fps, y = 480, size = 520}: any) => {
  const s = pop(f, fps);
  const bob = Math.sin(f / 9) * 10;
  return <Center y={y}><div style={{transform: `scale(${s}) translateY(${bob}px) rotate(${(1 - s) * -12}deg)`}}><Emoji code={code} size={size} /></div></Center>;
};

const Card: React.FC<{style?: React.CSSProperties; children: React.ReactNode}> = ({style, children}) => (
  <div style={{width: 900, borderRadius: 48, background: '#fff', boxShadow: '0 30px 0 rgba(0,0,0,0.22), 0 0 0 10px rgba(0,0,0,0.9)', ...style}}>{children}</div>
);

const Sms = ({beat, f, fps}: any) => {
  const s = pop(f, fps, 2);
  return (
    <>
      <HeroEmoji code={beat.emoji} f={f} fps={fps} y={300} size={300} />
      <Center y={820}>
        <div style={{transform: `scale(${s}) rotate(${(1 - s) * 6}deg)`}}>
          <Card style={{padding: 44, background: '#f2f2f7'}}>
            <div style={{fontSize: 34, fontWeight: 700, color: '#6b6b76', marginBottom: 18}}>Text Message · now</div>
            <div style={{fontSize: 48, fontWeight: 800, color: '#111', marginBottom: 14}}>{beat.ui.from}</div>
            <div style={{background: '#e5e5ea', borderRadius: 36, padding: '30px 36px', fontSize: 50, fontWeight: 500, color: '#111', lineHeight: 1.25}}>
              {beat.ui.msg}
            </div>
          </Card>
        </div>
      </Center>
    </>
  );
};

const Call = ({beat, f, fps}: any) => {
  const s = pop(f, fps, 1);
  const pulse = 1 + 0.06 * Math.sin(f / 4);
  const shake = Math.sin(f * 1.4) * 4;
  return (
    <Center y={650}>
      <div style={{transform: `scale(${s}) translateX(${shake}px)`}}>
        <Card style={{padding: '60px 50px', background: '#1c1c1e', color: '#fff', textAlign: 'center'}}>
          <div style={{fontSize: 42, color: '#9a9aa2', fontWeight: 600}}>incoming call</div>
          <div style={{margin: '30px auto', width: 330, height: 330, borderRadius: 200, background: '#3a3a3c', display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${pulse})`}}>
            <Emoji code={beat.emoji} size={260} />
          </div>
          <div style={{fontSize: 84, fontWeight: 800}}>{beat.ui.name}</div>
          <div style={{fontSize: 44, color: '#9a9aa2', marginTop: 6}}>{beat.ui.sub}</div>
          <div style={{display: 'flex', justifyContent: 'space-around', marginTop: 54}}>
            <div style={{width: 190, height: 190, borderRadius: 100, background: '#ff3b30', fontSize: 90, lineHeight: '190px'}}>✕</div>
            <div style={{width: 190, height: 190, borderRadius: 100, background: '#34c759', fontSize: 90, lineHeight: '190px', transform: `scale(${pulse})`}}>✆</div>
          </div>
        </Card>
      </div>
    </Center>
  );
};

const Chat = ({beat, f, fps}: any) => {
  const {q, a} = beat.ui;
  const qEnd = 8 + Math.ceil((q.length / 45) * 30);
  const showTyping = f >= qEnd + 2 && f < qEnd + 22;
  const aStart = qEnd + 22;
  const s = pop(f, fps, 1);
  return (
    <>
      <HeroEmoji code={beat.emoji} f={f} fps={fps} y={290} size={280} />
      <Center y={820}>
        <div style={{transform: `scale(${s})`}}>
          <Card style={{padding: 40, background: '#fff', width: 940}}>
            <div style={{display: 'flex', justifyContent: 'flex-end', marginBottom: 26}}>
              <div style={{background: '#2563eb', color: '#fff', borderRadius: '40px 40px 8px 40px', padding: '28px 36px', fontSize: 52, fontWeight: 600, maxWidth: 780, lineHeight: 1.25, minHeight: 60}}>
                {typed(q, f, 8, 45)}
              </div>
            </div>
            {showTyping && <div style={{background: '#eef0f4', borderRadius: 40, padding: '26px 40px', fontSize: 60, width: 190, letterSpacing: 6}}>{['•', '••', '•••'][Math.floor(f / 5) % 3]}</div>}
            {f >= aStart && (
              <div style={{display: 'flex', gap: 18, alignItems: 'flex-start'}}>
                <div style={{width: 80, height: 80, borderRadius: 40, background: AMBER, flex: 'none', fontSize: 44, textAlign: 'center', lineHeight: '80px'}}>✦</div>
                <div style={{background: '#eef0f4', color: '#111', borderRadius: '8px 40px 40px 40px', padding: '28px 36px', fontSize: 50, fontWeight: 500, lineHeight: 1.28}}>
                  {typed(a, f, aStart, 70)}
                </div>
              </div>
            )}
          </Card>
        </div>
      </Center>
    </>
  );
};

const Email = ({beat, f, fps}: any) => {
  const s = pop(f, fps, 1);
  return (
    <Center y={620}>
      <div style={{transform: `scale(${s})`}}>
        <Card style={{padding: 0, overflow: 'hidden', width: 940}}>
          <div style={{background: '#eaf1fb', padding: '26px 40px', fontSize: 40, fontWeight: 700, color: '#1d4ed8'}}>New message</div>
          <div style={{padding: '24px 40px', fontSize: 38, color: '#555', borderBottom: '2px solid #eee'}}>To: <b style={{color: '#111'}}>{beat.ui.to}</b></div>
          <div style={{padding: '24px 40px', fontSize: 38, color: '#555', borderBottom: '2px solid #eee'}}>Subject: <b style={{color: '#111'}}>{beat.ui.subject}</b></div>
          <div style={{padding: '34px 40px', fontSize: 46, color: '#111', lineHeight: 1.32, minHeight: 520, whiteSpace: 'pre-wrap', fontWeight: 500}}>
            {typed(beat.ui.body, f, 6, 70)}<span style={{opacity: Math.floor(f / 8) % 2}}>|</span>
          </div>
        </Card>
      </div>
    </Center>
  );
};

const Letter = ({beat, f, fps}: any) => {
  const s = pop(f, fps, 1);
  const lines = beat.ui.lines || [];
  return (
    <Center y={620}>
      <div style={{transform: `scale(${s}) rotate(${-3 + (1 - s) * 10}deg)`}}>
        <Card style={{padding: '50px 56px', background: '#fffdf5', borderRadius: 14, width: 860, minHeight: 760}}>
          <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start'}}>
            <div style={{fontSize: 40, fontWeight: 800, color: '#777', letterSpacing: 2}}>{beat.ui.from}</div>
            <div style={{border: '6px solid #b91c1c', color: '#b91c1c', fontWeight: 800, fontSize: 44, padding: '4px 18px', transform: 'rotate(8deg)'}}>{beat.ui.stamp}</div>
          </div>
          <div style={{marginTop: 40}}>
            {lines.map((l: string, i: number) => (
              <div key={i} style={{fontSize: 38, color: i === lines.length - 1 ? '#b91c1c' : '#666', fontWeight: i === lines.length - 1 ? 800 : 500, lineHeight: 1.35, marginBottom: 14, fontFamily: 'Georgia, serif'}}>{l}</div>
            ))}
            {[0, 1, 2, 3].map((i) => <div key={i} style={{height: 14, background: '#e4e0d3', borderRadius: 7, margin: '22px 0', width: `${92 - i * 11}%`}} />)}
          </div>
        </Card>
      </div>
    </Center>
  );
};

const Tip = ({beat, f, fps}: any) => {
  const s = pop(f, fps, 1);
  const lines: string[] = beat.ui.lines;
  const total = beat.end - beat.start;
  return (
    <>
      <HeroEmoji code={beat.emoji} f={f} fps={fps} y={290} size={280} />
      <Center y={830}>
        <div style={{transform: `scale(${s})`}}>
          <Card style={{padding: '48px 50px', background: '#fffdf5', width: 940}}>
            <div style={{fontSize: 56, fontWeight: 800, color: NAVY, letterSpacing: 2, marginBottom: 26}}>{beat.ui.title}</div>
            {lines.map((l, i) => {
              const at = 14 + i * Math.max(18, (total * 30 * 0.7) / lines.length);
              const p = pop(f, fps, at);
              return (
                <div key={i} style={{display: 'flex', alignItems: 'center', gap: 26, margin: '22px 0', opacity: Math.min(1, p * 2), transform: `translateX(${(1 - p) * 120}px)`}}>
                  <div style={{width: 76, height: 76, borderRadius: 38, background: '#16a34a', color: '#fff', fontSize: 52, textAlign: 'center', lineHeight: '76px', flex: 'none', fontWeight: 800}}>✓</div>
                  <div style={{fontSize: 52, fontWeight: 700, color: '#111', lineHeight: 1.2}}>{l}</div>
                </div>
              );
            })}
          </Card>
        </div>
      </Center>
    </>
  );
};

const Stat = ({beat, f, fps}: any) => {
  const {value = 0, prefix = '', suffix = '', label = ''} = beat.ui;
  const p = interpolate(f, [4, 30], [0, 1], {extrapolateRight: 'clamp', extrapolateLeft: 'clamp'});
  const n = Math.round(value * (1 - Math.pow(1 - p, 3)));
  const s = pop(f, fps, 1);
  return (
    <>
      <HeroEmoji code={beat.emoji} f={f} fps={fps} y={300} size={320} />
      <Center y={780}>
        <div style={{transform: `scale(${s})`, textAlign: 'center'}}>
          <div style={{fontWeight: 800, fontSize: 250, color: '#fff', WebkitTextStroke: '18px #000', paintOrder: 'stroke fill' as any, lineHeight: 1, textShadow: '0 16px 0 rgba(0,0,0,0.4)'}}>
            {prefix}{n.toLocaleString('en-US')}{suffix}
          </div>
          <div style={{fontWeight: 800, fontSize: 64, color: '#ffe14d', WebkitTextStroke: '10px #000', paintOrder: 'stroke fill' as any, marginTop: 20}}>{label}</div>
        </div>
      </Center>
    </>
  );
};

const Crowd = ({beat, f, fps}: any) => {
  const items = beat.ui.items || ['1f4bb', '1f4bb', '1f4bb', '1f4bb', '1f4bb', '1f4bb'];
  return (
    <Center y={620}>
      <div style={{display: 'grid', gridTemplateColumns: 'repeat(3, 300px)', gap: 24}}>
        {items.map((c: string, i: number) => {
          const s = pop(f, fps, i * 3);
          return <div key={i} style={{width: 300, height: 300, borderRadius: 40, background: 'rgba(255,255,255,0.92)', boxShadow: '0 12px 0 rgba(0,0,0,0.3)', display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${s}) rotate(${Math.sin(f / 7 + i) * 3}deg)`}}>
            <Emoji code={c} size={230} /></div>;
        })}
      </div>
    </Center>
  );
};

const Cta = ({beat, f, fps}: any) => {
  const s = pop(f, fps, 0);
  const sun = pop(f, fps, 10);
  return (
    <AbsoluteFill style={{background: NAVY, justifyContent: 'center', alignItems: 'center'}}>
      <div style={{textAlign: 'center', transform: `scale(${s})`}}>
        <div style={{fontSize: 210, fontWeight: 800, color: OFFWHITE, letterSpacing: -6, position: 'relative', display: 'inline-block'}}>
          r<span style={{position: 'relative'}}>ı<span style={{position: 'absolute', left: '50%', top: -10, width: 56, height: 56, marginLeft: -28, borderRadius: 40, background: AMBER, transform: `scale(${sun})`, boxShadow: `0 0 ${40 * sun}px ${AMBER}`}} /></span>side
        </div>
        <div style={{fontSize: 62, color: OFFWHITE, fontWeight: 700, marginTop: 10}}>Live AI classes in small groups</div>
        <div style={{display: 'inline-block', marginTop: 70, background: AMBER, color: NAVY, fontWeight: 800, fontSize: 72, padding: '24px 60px', borderRadius: 100, transform: `scale(${pop(f, fps, 14)})`}}>First class free</div>
        <div style={{fontSize: 64, color: OFFWHITE, fontWeight: 700, marginTop: 50, opacity: 0.9}}>riside.com</div>
      </div>
    </AbsoluteFill>
  );
};

export const Scene: React.FC<{beat: any; f: number; fps: number}> = ({beat, f, fps}) => {
  switch (beat.scene) {
    case 'sms': return <Sms beat={beat} f={f} fps={fps} />;
    case 'call': return <Call beat={beat} f={f} fps={fps} />;
    case 'chat': return <Chat beat={beat} f={f} fps={fps} />;
    case 'email': return <Email beat={beat} f={f} fps={fps} />;
    case 'letter': return <Letter beat={beat} f={f} fps={fps} />;
    case 'tip': return <Tip beat={beat} f={f} fps={fps} />;
    case 'stat': return <Stat beat={beat} f={f} fps={fps} />;
    case 'crowd': return <Crowd beat={beat} f={f} fps={fps} />;
    case 'cta': return <Cta beat={beat} f={f} fps={fps} />;
    default: return <HeroEmoji code={beat.emoji} f={f} fps={fps} y={560} size={620} />;
  }
};
