import React from 'react';
import {AbsoluteFill, interpolate, spring} from 'remotion';
import {FPS} from './theme';

export const Captions: React.FC<{beat: any; f: number}> = ({beat, f}) => {
  const t = beat.start + f / FPS;
  const words: {w: string; t: number}[] = beat.words;
  let active = 0;
  words.forEach((w, i) => { if (t >= w.t) active = i; });
  const pop = (i: number) => (i === active ? 1.08 : 1);
  return (
    <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 300}}>
      <div style={{width: 940, textAlign: 'center', fontWeight: 800, fontSize: 78, lineHeight: 1.18, textTransform: 'uppercase',
        letterSpacing: -1, WebkitTextStroke: '10px #000', paintOrder: 'stroke fill' as any, textShadow: '0 8px 0 rgba(0,0,0,0.35)'}}>
        {words.map((w, i) => {
          const shown = t >= w.t - 0.02;
          return (
            <span key={i} style={{display: 'inline-block', margin: '0 12px', color: i === active ? '#ffe14d' : '#fff', opacity: shown ? 1 : 0.3,
              transform: `scale(${pop(i)})`}}>{w.w}</span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
