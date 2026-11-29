import React from 'react';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame, useVideoConfig, interpolate, Easing} from 'remotion';
import words from './words.json';
type W = {text: string; start: number; end: number};
const W = words as W[];
// group into pages of 3 words
const pages: W[][] = [];
for (let i = 0; i < W.length; i += 3) pages.push(W.slice(i, i + 3));
export const Captioned: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const page = pages.find((p) => t >= p[0].start && t < p[p.length - 1].end + 0.08) ?? null;
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      <OffthreadVideo src={staticFile('v.mp4')} />
      {page && (
        <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: 430}}>
          <div style={{display: 'flex', gap: 22, flexWrap: 'wrap', justifyContent: 'center', maxWidth: 980}}>
            {page.map((w, i) => {
              const active = t >= w.start && t < w.end;
              const pop = interpolate(t, [w.start, w.start + 0.12], [0.85, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(0.16, 1, 0.3, 1)});
              const shown = t >= w.start;
              return (
                <span key={i} style={{
                  fontFamily: 'Arial Black, Arial, sans-serif', fontWeight: 900, fontSize: 96, textTransform: 'uppercase',
                  color: active ? '#FFE135' : 'white', opacity: shown ? 1 : 0.0,
                  WebkitTextStroke: '10px black', paintOrder: 'stroke fill',
                  scale: active ? String(pop * 1.08) : '1', textShadow: '0 8px 18px rgba(0,0,0,0.6)'}}>{w.text.replace(/[,.]$/, '')}</span>
              );
            })}
          </div>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};
