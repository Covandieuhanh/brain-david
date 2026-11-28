import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {Thumb} from './thumbnail';

registerRoot(() => <Composition id="thumbnail" component={Thumb} fps={30} width={1280} height={720} durationInFrames={1}
  defaultProps={{bg: 'background-1.jpg', l1: '', l2: ''}} />);
