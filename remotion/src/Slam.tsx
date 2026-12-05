import React from 'react';
import {AbsoluteFill, spring, useVideoConfig} from 'remotion';

export const Slam: React.FC<{text: string; f: number}> = ({text, f}) => {
  const {fps} = useVideoConfig();
  const s = spring({frame: f - 6, fps, config: {damping: 8, stiffness: 220, mass: 0.7}});
  return (
    <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', paddingTop: 100}}>
      <div style={{transform: `scale(${s * 1}) rotate(-4deg)`, opacity: Math.min(1, s * 2), fontWeight: 800, fontSize: text.length > 9 ? 150 : 190, color: '#ffe14d', textAlign: 'center',
        lineHeight: 1, WebkitTextStroke: '16px #000', paintOrder: 'stroke fill' as any, textShadow: '0 14px 0 rgba(0,0,0,0.4)', maxWidth: 1000}}>{text}</div>
    </AbsoluteFill>
  );
};
