import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate, spring} from 'remotion';
import {FONT, FPS} from './theme';
import {Background} from './Background';
import {Captions} from './Captions';
import {Scene} from './scenes';
import {Slam} from './Slam';

const fontCss = `
@font-face{font-family:'Poppins';font-weight:500;src:url(${staticFile('fonts/poppins-latin-500-normal.woff2')}) format('woff2');}
@font-face{font-family:'Poppins';font-weight:700;src:url(${staticFile('fonts/poppins-latin-700-normal.woff2')}) format('woff2');}
@font-face{font-family:'Poppins';font-weight:800;src:url(${staticFile('fonts/poppins-latin-800-normal.woff2')}) format('woff2');}`;

export const Short: React.FC<{id: string; timing: any}> = ({id, timing}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  if (!timing) return null;
  return (
    <AbsoluteFill style={{fontFamily: FONT, background: '#000'}}>
      <style>{fontCss}</style>
      <Audio src={staticFile(`audio/${id}.wav`)} />
      {timing.beats.map((b: any, i: number) => {
        const from = Math.round(b.start * fps);
        const dur = Math.max(1, Math.round(b.end * fps) - from);
        return (
          <Sequence key={i} from={from} durationInFrames={dur + (i === timing.beats.length - 1 ? 30 : 0)}>
            <BeatView beat={b} index={i} last={i === timing.beats.length - 1} dur={dur} />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};

const BeatView: React.FC<{beat: any; index: number; last: boolean; dur: number}> = ({beat, index, last, dur}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const punch = spring({frame: f, fps, config: {damping: 12, stiffness: 160}});
  const scale = interpolate(punch, [0, 1], [1.1, 1.0]) + interpolate(f, [0, dur], [0, 0.03]);
  const flash = interpolate(f, [0, 5], [index === 0 ? 0 : 0.85, 0], {extrapolateRight: 'clamp'});
  const isCta = beat.scene === 'cta';
  return (
    <AbsoluteFill>
      <Background colors={beat.bg} seed={index} />
      <AbsoluteFill style={{transform: `scale(${scale})`}}>
        <Scene beat={beat} f={f} fps={fps} />
        {beat.slam && <Slam text={beat.slam} f={f} />}
      </AbsoluteFill>
      {!isCta && <Captions beat={beat} f={f} />}
      <AbsoluteFill style={{background: '#fff', opacity: flash}} />
    </AbsoluteFill>
  );
};
