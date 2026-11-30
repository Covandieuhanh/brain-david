import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {Thumbnail} from './thumbnail';

registerRoot(() => <Composition id="thumbnail" component={Thumbnail} fps={30} width={1280} height={720} durationInFrames={1}
  defaultProps={{background: 'background-1.jpg', leadLine: '', mainLine: ''}} />);
