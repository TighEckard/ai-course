import React from 'react';
import {Composition, staticFile} from 'remotion';
import {Short} from './Short';
import {FPS} from './theme';

export const Root: React.FC = () => (
  <Composition
    id="Short"
    component={Short}
    width={1080}
    height={1920}
    fps={FPS}
    durationInFrames={FPS * 20}
    defaultProps={{id: 'intern', timing: null as any}}
    calculateMetadata={async ({props}) => {
      const timing = await (await fetch(staticFile(`timing/${props.id}.json`))).json();
      return {durationInFrames: Math.ceil((timing.dur + 0.25) * FPS), props: {...props, timing}};
    }}
  />
);
