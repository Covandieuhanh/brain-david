// Tự tổng hợp hiệu ứng âm thanh + nhạc nền (không bản quyền): node build-audio.mjs
import fs from 'node:fs';

const SAMPLE_RATE = 48000;
const outputDirectory = 'public/sound-effects';
fs.mkdirSync(outputDirectory, {recursive: true});

const writeWav = (name, left, right = left) => {
  const sampleCount = left.length, buffer = Buffer.alloc(44 + sampleCount * 4);
  buffer.write('RIFF', 0); buffer.writeUInt32LE(36 + sampleCount * 4, 4); buffer.write('WAVEfmt ', 8);
  buffer.writeUInt32LE(16, 16); buffer.writeUInt16LE(1, 20); buffer.writeUInt16LE(2, 22);
  buffer.writeUInt32LE(SAMPLE_RATE, 24); buffer.writeUInt32LE(SAMPLE_RATE * 4, 28); buffer.writeUInt16LE(4, 32); buffer.writeUInt16LE(16, 34);
  buffer.write('data', 36); buffer.writeUInt32LE(sampleCount * 4, 40);
  for (let i = 0; i < sampleCount; i++) {
    buffer.writeInt16LE(Math.round(Math.max(-1, Math.min(1, left[i])) * 32767), 44 + i * 4);
    buffer.writeInt16LE(Math.round(Math.max(-1, Math.min(1, right[i])) * 32767), 46 + i * 4);
  }
  fs.writeFileSync(`${outputDirectory}/${name}.wav`, buffer);
};
const emptySamples = (seconds) => new Float32Array(Math.round(seconds * SAMPLE_RATE));
const normalize = (samples, peak = 0.9) => { let maximum = 0; for (const value of samples) maximum = Math.max(maximum, Math.abs(value)); for (let i = 0; i < samples.length; i++) samples[i] *= peak / (maximum || 1); return samples; };
let seed = 7; const randomNoise = () => ((seed = (seed * 16807) % 2147483647) / 2147483647) * 2 - 1;
// Lọc một cực đơn giản
const lowPass = (samples, cutoffFrequency) => { const coefficient = 1 - Math.exp(-2 * Math.PI * cutoffFrequency / SAMPLE_RATE); let smoothed = 0; for (let i = 0; i < samples.length; i++) samples[i] = smoothed += coefficient * (samples[i] - smoothed); return samples; };
const highPass = (samples, cutoffFrequency) => { const lowPassed = Float32Array.from(samples); lowPass(lowPassed, cutoffFrequency); for (let i = 0; i < samples.length; i++) samples[i] -= lowPassed[i]; return samples; };

// whoosh: tiếng gió quét
{ const samples = emptySamples(0.55); let firstStage = 0, secondStage = 0;
  for (let i = 0; i < samples.length; i++) { const progress = i / samples.length; const cutoffFrequency = 300 + 5000 * Math.sin(Math.PI * progress);
    const coefficient = 1 - Math.exp(-2 * Math.PI * cutoffFrequency / SAMPLE_RATE); firstStage += coefficient * (randomNoise() - firstStage); secondStage += coefficient * (firstStage - secondStage);
    samples[i] = (firstStage - secondStage) * Math.sin(Math.PI * progress) ** 2; }
  writeWav('whoosh', normalize(samples, 0.8)); }

// ding: chuông (3 cao độ tăng dần cho 1-2-3 năm)
[[1318.5, 'ding1'], [1568, 'ding2'], [1760, 'ding3'], [2093, 'ding4']].forEach(([frequency, name]) => {
  const samples = emptySamples(0.9);
  for (let i = 0; i < samples.length; i++) { const time = i / SAMPLE_RATE;
    samples[i] = (Math.sin(2 * Math.PI * frequency * time) + 0.45 * Math.sin(2 * Math.PI * frequency * 2.76 * time) * Math.exp(-time * 9) + 0.25 * Math.sin(2 * Math.PI * frequency * 5.4 * time) * Math.exp(-time * 18)) * Math.exp(-time * 4.5) * Math.min(1, time * 400); }
  writeWav(name, normalize(samples, 0.7)); });

// boom: trống trầm điện ảnh
{ const samples = emptySamples(1.4); let phase = 0;
  for (let i = 0; i < samples.length; i++) { const time = i / SAMPLE_RATE; const frequency = 38 + 90 * Math.exp(-time * 7); phase += 2 * Math.PI * frequency / SAMPLE_RATE;
    samples[i] = Math.sin(phase) * Math.exp(-time * 2.6) + 0.35 * randomNoise() * Math.exp(-time * 22); }
  lowPass(samples, 2500); writeWav('boom', normalize(samples, 0.95)); }

// pop: bật chữ
{ const samples = emptySamples(0.12); let phase = 0;
  for (let i = 0; i < samples.length; i++) { const time = i / SAMPLE_RATE; phase += 2 * Math.PI * (500 + 9000 * time) / SAMPLE_RATE; samples[i] = Math.sin(phase) * Math.exp(-time * 35); }
  writeWav('pop', normalize(samples, 0.7)); }

// shutter: máy ảnh chụp (đóng băng khung)
{ const samples = emptySamples(0.25);
  for (let i = 0; i < samples.length; i++) { const time = i / SAMPLE_RATE; samples[i] = randomNoise() * (Math.exp(-time * 120) + (time > 0.09 ? 0.8 * Math.exp(-(time - 0.09) * 90) : 0)); }
  highPass(samples, 1500); writeWav('shutter', normalize(samples, 0.8)); }

// rewind: tua băng
{ const samples = emptySamples(0.8); let phase = 0;
  for (let i = 0; i < samples.length; i++) { const progress = i / samples.length; const frequency = 200 + 1800 * progress * progress; phase += 2 * Math.PI * frequency / SAMPLE_RATE;
    samples[i] = (Math.sign(Math.sin(phase)) * 0.35 + randomNoise() * 0.5) * Math.sin(Math.PI * progress) * (0.7 + 0.3 * Math.sin(2 * Math.PI * 22 * i / SAMPLE_RATE)); }
  lowPass(samples, 4000); writeWav('rewind', normalize(samples, 0.6)); }

// sting: hợp âm đi lên cho tiêu đề
{ const samples = emptySamples(2.2); const notes = [523.25, 659.25, 783.99, 1046.5];
  notes.forEach((frequency, noteIndex) => { const delay = noteIndex * 0.09;
    for (let i = Math.round(delay * SAMPLE_RATE); i < samples.length; i++) { const time = i / SAMPLE_RATE - delay;
      samples[i] += (Math.sin(2 * Math.PI * frequency * time) + 0.3 * Math.sin(4 * Math.PI * frequency * time) + 0.15 * Math.sin(6 * Math.PI * frequency * time)) * Math.exp(-time * 1.6) * Math.min(1, time * 300); } });
  writeWav('sting', normalize(samples, 0.6)); }

// tada: chúc mừng (kèn đồng giả lập)
{ const samples = emptySamples(2.0); const chord = [[523.25, 0], [659.25, 0], [783.99, 0], [1046.5, 0.18], [1318.5, 0.18]];
  chord.forEach(([frequency, delay]) => { let phase = 0;
    for (let i = Math.round(delay * SAMPLE_RATE); i < samples.length; i++) { const time = i / SAMPLE_RATE - delay; phase += 2 * Math.PI * frequency * (1 + 0.004 * Math.sin(2 * Math.PI * 5.5 * time)) / SAMPLE_RATE;
      let value = 0; for (let harmonic = 1; harmonic <= 6; harmonic++) value += Math.sin(harmonic * phase) / harmonic; samples[i] += value * Math.min(1, time * 30) * Math.exp(-Math.max(0, time - 0.5) * 2.2); } });
  lowPass(samples, 3500); writeWav('tada', normalize(samples, 0.6)); }

// Nhạc nền 118 nhịp mỗi phút, vòng hợp âm C - Am - F - G, khoảng 80 giây
{ const BEATS_PER_MINUTE = 118, beatSeconds = 60 / BEATS_PER_MINUTE, durationSeconds = 80, left = emptySamples(durationSeconds), right = emptySamples(durationSeconds);
  const chords = [[261.63, 329.63, 392], [220, 261.63, 329.63], [174.61, 220, 261.63], [196, 246.94, 293.66]];
  const bassRoot = [65.41, 55, 43.65, 49];
  const add = (buffer, startIndex, generate, length) => { for (let i = 0; i < length && startIndex + i < buffer.length; i++) buffer[startIndex + i] += generate(i / SAMPLE_RATE); };
  const beatCount = Math.floor(durationSeconds / beatSeconds);
  for (let beatIndex = 0; beatIndex < beatCount; beatIndex++) {
    const startSample = Math.round(beatIndex * beatSeconds * SAMPLE_RATE), bar = Math.floor(beatIndex / 4), currentChord = chords[bar % 4], root = bassRoot[bar % 4];
    // kick
    let phase = 0; const kick = (time) => { phase += 2 * Math.PI * (45 + 100 * Math.exp(-time * 30)) / SAMPLE_RATE; return 0.9 * Math.sin(phase) * Math.exp(-time * 7); };
    add(left, startSample, kick, SAMPLE_RATE * 0.35); phase = 0; add(right, startSample, kick, SAMPLE_RATE * 0.35);
    // clap ở phách 2 và 4
    if (beatIndex % 2 === 1) { const clap = (time) => 0.35 * randomNoise() * (Math.exp(-time * 30) + 0.5 * Math.exp(-Math.abs(time - 0.012) * 300)); add(left, startSample, clap, SAMPLE_RATE * 0.2); add(right, startSample, clap, SAMPLE_RATE * 0.2); }
    // hi-hat nửa phách
    const hiHat = (time) => 0.12 * randomNoise() * Math.exp(-time * 90);
    add(left, startSample + Math.round(beatSeconds * SAMPLE_RATE / 2), hiHat, SAMPLE_RATE * 0.05); add(right, startSample + Math.round(beatSeconds * SAMPLE_RATE / 2) + 40, hiHat, SAMPLE_RATE * 0.05);
    // bass nảy theo móc 1/8
    [0, 0.5].forEach((offset, noteIndex) => { const frequency = root * (noteIndex ? 2 : 1); let bassPhase = 0;
      const bass = (time) => { bassPhase += 2 * Math.PI * frequency / SAMPLE_RATE; return 0.32 * (Math.sin(bassPhase) + 0.3 * Math.sin(2 * bassPhase)) * Math.exp(-time * 6); };
      add(left, startSample + Math.round(offset * beatSeconds * SAMPLE_RATE), bass, SAMPLE_RATE * beatSeconds * 0.5); bassPhase = 0; add(right, startSample + Math.round(offset * beatSeconds * SAMPLE_RATE), bass, SAMPLE_RATE * beatSeconds * 0.5); });
    // hợp âm pluck ở phách lệch (off-beat) kiểu vui tươi
    currentChord.forEach((frequency, noteIndex) => { const pluck = (time) => 0.07 * (Math.sin(2 * Math.PI * frequency * 2 * time) + 0.4 * Math.sin(2 * Math.PI * frequency * 4 * time)) * Math.exp(-time * 9);
      add(noteIndex % 2 ? left : right, startSample + Math.round(beatSeconds * SAMPLE_RATE / 2), pluck, SAMPLE_RATE * 0.4); add(noteIndex % 2 ? right : left, startSample + Math.round(beatSeconds * SAMPLE_RATE / 2), (time) => 0.5 * pluck(time), SAMPLE_RATE * 0.4); });
    // giai điệu chuông nhỏ mỗi 2 phách
    if (beatIndex % 2 === 0) { const melody = [currentChord[2] * 2, currentChord[1] * 2, currentChord[0] * 4, currentChord[2] * 2][(beatIndex / 2) % 4];
      add(left, startSample, (time) => 0.06 * Math.sin(2 * Math.PI * melody * time) * Math.exp(-time * 5), SAMPLE_RATE * 0.6);
      add(right, startSample, (time) => 0.06 * Math.sin(2 * Math.PI * melody * time) * Math.exp(-time * 5), SAMPLE_RATE * 0.6); }
  }
  lowPass(left, 9000); lowPass(right, 9000);
  let maximum = 0; for (let i = 0; i < left.length; i++) maximum = Math.max(maximum, Math.abs(left[i]), Math.abs(right[i]));
  for (let i = 0; i < left.length; i++) { left[i] = Math.tanh(left[i] / maximum * 1.2) * 0.8; right[i] = Math.tanh(right[i] / maximum * 1.2) * 0.8; }
  writeWav('music', left, right); }

console.log('Đã tạo xong các tệp âm thanh:', fs.readdirSync(outputDirectory).join(' '));
