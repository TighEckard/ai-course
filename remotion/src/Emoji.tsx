import React, {useEffect, useState} from 'react';
import {continueRender, delayRender, staticFile} from 'remotion';
import {Lottie, LottieAnimationData} from '@remotion/lottie';

export const Emoji: React.FC<{code: string; size: number}> = ({code, size}) => {
  const [data, setData] = useState<LottieAnimationData | null>(null);
  const [handle] = useState(() => delayRender(`emoji ${code}`));
  useEffect(() => {
    fetch(staticFile(`lottie/${code}.json`)).then((r) => (r.ok ? r.json() : Promise.reject())).then((d) => { setData(d); continueRender(handle); })
      .catch(() => { setData(null); continueRender(handle); });
  }, [code, handle]);
  if (!data) {
    const ch = String.fromCodePoint(...code.split('_').map((h) => parseInt(h, 16)));
    return <div style={{fontSize: size * 0.8, lineHeight: 1, width: size, height: size, textAlign: 'center'}}>{ch}</div>;
  }
  return <Lottie animationData={data} style={{width: size, height: size}} loop />;
};
