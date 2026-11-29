import React from 'react';
import {Composition} from 'remotion';
import {Captioned} from './Captioned';
export const Root: React.FC = () => (
  <Composition id="Captioned" component={Captioned} durationInFrames={530} fps={30} width={1080} height={1920} />
);
