import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';

export const Background: React.FC<{colors?: string[]; seed: number}> = ({colors = ['#3a86ff', '#1d4ed8'], seed}) => {
  const f = useCurrentFrame();
  const rot = f * 0.6 + seed * 40;
  return (
    <AbsoluteFill style={{background: `linear-gradient(160deg, ${colors[0]}, ${colors[1]})`, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: -700, top: -300, width: 2500, height: 2500, transform: `rotate(${rot}deg)`,
        background: 'repeating-conic-gradient(rgba(255,255,255,0.10) 0deg 12deg, rgba(255,255,255,0) 12deg 30deg)'}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 38%, rgba(255,255,255,0.18), rgba(0,0,0,0.28) 85%)'}} />
    </AbsoluteFill>
  );
};
