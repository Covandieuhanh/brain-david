// Hai khung của cùng một mẫu: thumbnail ngang 1280×720 (video ngang đăng YouTube) và ảnh bìa dọc 1080×1920 (mọi video xuất dọc).
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {Thumbnail} from './thumbnail';

const defaultProps = {background: 'background-1.jpg', leadLine: '', mainLine: ''};

registerRoot(() => (
  <>
    <Composition id="thumbnail" component={Thumbnail} fps={30} width={1280} height={720} durationInFrames={1} defaultProps={defaultProps} />
    <Composition id="cover-vertical" component={Thumbnail} fps={30} width={1080} height={1920} durationInFrames={1}
      defaultProps={{...defaultProps, vertical: true}} />
  </>
));
