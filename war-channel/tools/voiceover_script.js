const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, Header, Footer, PageNumber, AlignmentType, HeadingLevel, LevelFormat,
  Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle, PageBreak } = require('docx');
const [,, src, out] = process.argv;
const WPM = 150, F = 'Arial', INK = '1F2933', GREY = '5B6675', BLUE = '1F5A7A';
const paras = fs.readFileSync(src, 'utf8').split(/\n\s*\n/).map(p => p.trim()).filter(Boolean);
const TITLE = 'What the Japanese Really Thought When the First Americans Landed';
const sections = [
  ['The road to Yokohama', 'On the thirtieth of August', 'Low and steady, like someone describing a photograph. Leave a full beat after "In one of them sat General Douglas MacArthur." and a longer one after "had his back turned to the Americans." Do not rush the list of people. "We will come back to them" is a quiet promise, not a shout.'],
  ['The voice at noon', 'Her name was Yoshizawa', 'Gentle and close, as if reading over her shoulder. Slow down for "in an instant the streets were dead quiet" and leave silence after it. Read the Emperor\'s line plainly and a little slower than the rest. "The war was over. They were still alive." is relief. The last two sentences turn cold.'],
  ['What they had been told', 'Everyone knew what the enemy', 'Flat and factual at first: this is what people were taught, not what you believe. Say the Japanese phrase carefully. Pause before "These are her words" and again after it. Read her memory simply, in a softer voice, without acting.'],
  ['Dying is cheap', 'And not everyone was ready', 'A little more tension. "The one that had surrendered, or the one that had not." should hang in the air. Pause before "Dying is cheap" and read that passage slowly and firmly. Warm up for the garden. "It was the first crack in the story." is quiet and final.'],
  ['Backs to the road', 'She had the place right', 'Pick up the pace slightly for the landing. Drop back down for "Which brings us back to that road." Give the two reporters\' answers evenly, with no favourite. "Protection, or respect." is thoughtful. The subscribe ask at the end is friendly and relaxed, one notch lighter than the rest, as if you had turned to the viewer.'],
  ['The doctor in Hiroshima', 'By the end of that year', 'Sombre but not heavy. This is a tired, decent man writing at night. Lift a little for the orphans on the steps. "He did not find a single one." is dry, almost wry. Leave a beat before the last line.'],
  ['Two boys', 'That October', 'Start plainly with the police instructions. Warm, almost smiling, for the first boy. Slow right down for the second. No drama on the gunshot: say it as flatly as he did. Pause before each boy\'s own words. "Two small boys. The same bomb." is four short beats.'],
  ['What could not be printed', 'Among the adults', 'Serious and plain. No outrage and no softening: state it and let it stand. A clear pause after "The fear had not been all propaganda." and after "The very first day." Keep the last two sentences level.'],
  ['Hunger', 'For most Japanese, though', 'Quiet. "It was hunger." stands alone, with silence before and after. Read the figures without hurry. Tender for the wedding kimono and the two rolls of bread. Brighten slightly for the school lunches. The final sentence is said simply, with a small pause before "at school".'],
  ['The photograph', 'One more moment', 'Measured, like describing the picture while looking at it. Let "the dignity was with the Emperor" land. Say the pun lightly, then translate it plainly. The last sentence is the point of the section: slow and clear.'],
  ['What is left', 'So what is left', 'Reflective. Plain for the facts about today. Slow down at "And it is running out." Read the two men\'s ages gently.'],
  ['The other side of the road', 'Go back, one last time', 'The slowest section. Return to the opening tone. Give each person in the list a breath. "That is what it looked like from the other side." is the last line of the story: let it end, then pause. The final ask is warm and direct, like speaking to one person.'],
];
const starts = sections.map(s => { const i = paras.findIndex(p => p.startsWith(s[1])); if (i < 0) throw new Error('missing ' + s[1]); return i; });
if (starts[0] !== 0) throw new Error('first marker');
const words = t => t.split(/\s+/).filter(Boolean).length;
const total = paras.reduce((a, p) => a + words(p), 0);
const len = w => { let s = Math.round(w / WPM * 60 / 5) * 5; const m = Math.floor(s / 60); s -= m * 60; return m ? `about ${m} min ${String(s).padStart(2, '0')} s` : `about ${s} seconds`; };
const pad = n => String(n).padStart(2, '0');
const N = sections.length;

const run = (t, o = {}) => new TextRun({ text: t, font: F, color: INK, size: 22, ...o });
const body = (t, o = {}) => new Paragraph({ spacing: { after: 120, line: 276 }, children: [run(t, o)] });
const h2 = t => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun({ text: t, font: F })] });
const num = t => new Paragraph({ numbering: { reference: 'steps', level: 0 }, spacing: { after: 80, line: 276 }, children: [run(t)] });
const bul = t => new Paragraph({ numbering: { reference: 'dots', level: 0 }, spacing: { after: 80, line: 276 }, children: [run(t)] });
const cell = (t, w, head) => new TableCell({
  width: { size: w, type: WidthType.DXA }, margins: { top: 80, bottom: 80, left: 120, right: 120 },
  shading: head ? { type: ShadingType.CLEAR, fill: 'DCE6EE', color: 'auto' } : undefined,
  children: [new Paragraph({ spacing: { after: 0 }, children: [run(t, { size: 20, bold: !!head })] })],
});
const W = [2400, 4160, 2800];
const wordsTable = [
  ['Yoshizawa Hisako', 'yo-shee-ZAH-wah hee-SAH-ko', 'Yo-shee-zah-wah Hee-sah-ko'],
  ['Kichiku Beiei', 'kee-chee-koo BAY-ay', 'Kee-chee-koo Bay-ay'],
  ['Saipan', 'sy-PAN', 'Sy-pan'],
  ['Kanagawa', 'kah-nah-GAH-wah', 'Kah-nah-gah-wah'],
  ['Masaka Ono', 'mah-SAH-kah OH-no', 'Mah-sah-kah Oh-no'],
  ['Atsugi', 'AHT-soo-ghee, with a hard g', 'Aht-soo-ghee'],
  ['Kanda', 'KAHN-dah', 'Kahn-dah'],
  ['Stutler', 'STUT-ler (best guess)', 'Stut-ler'],
  ['Michihiko Hachiya', 'mee-chee-HEE-ko hah-CHEE-yah', 'Mee-chee-hee-ko Hah-chee-yah'],
  ['Hirosuke Yokota', 'hee-ROSS-keh yo-KO-tah', 'Hee-ross-keh Yo-ko-tah'],
  ['Masaki Hironaka', 'mah-SAH-kee hee-ro-NAH-kah', 'Mah-sah-kee Hee-ro-nah-kah'],
  ['Nagai Kafu', 'nah-GUY kah-FOO', 'Nah-guy Kah-foo'],
  ['Ginza', 'GHIN-zah, with a hard g', 'Ghin-zah'],
  ['Yokosuka', 'yo-KOSS-kah', 'Yo-koss-kah'],
  ['Terasaki', 'teh-rah-SAH-kee', 'Teh-rah-sah-kee'],
  ['Demo-kurushi', 'DEH-mo koo-ROO-shee', 'Deh-mo koo-roo-shee'],
];
const table = new Table({
  width: { size: 9360, type: WidthType.DXA }, columnWidths: W,
  rows: [new TableRow({ tableHeader: true, children: ['Word in the script', 'How it should sound', 'If the AI gets it wrong, type'].map((t, i) => cell(t, W[i], true)) }),
    ...wordsTable.map(r => new TableRow({ children: r.map((t, i) => cell(t, W[i])) }))],
});

const front = [
  new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun({ text: 'Voiceover script', font: F })] }),
  new Paragraph({ spacing: { after: 80, line: 276 }, children: [new TextRun({ text: 'Video 1: ', font: F, bold: true, color: BLUE, size: 26 }), new TextRun({ text: TITLE, font: F, color: BLUE, size: 26 })] }),
  new Paragraph({ spacing: { after: 240, line: 276 }, children: [new TextRun({ text: `${N} sections · ${total.toLocaleString('en-US')} words · about ${Math.round(total / WPM * 2) / 2} minutes of voice at ${WPM} words a minute (about 18 minutes with a faster voice, 21 with a slower one)`, font: F, color: GREY, size: 22 })] }),
  h2('How to use this script'),
  num(`Make one audio file per section. Each section starts on a new page and gives its file name, 01.mp3 to ${pad(N)}.mp3.`),
  num('Paste only the text inside the shaded box. Never paste the heading, the file name or the "How to read it" line: the AI will read them aloud.'),
  num('Use the "How to read it" line to set the tone. If your tool has a style or emotion setting, use it there; otherwise just pick the take that sounds closest.'),
  num(`Use the same voice and the same settings for all ${N} sections, so the video sounds like one narrator.`),
  num('Listen to every section before you upload. If one word comes out wrong, fix it with the table below and regenerate only that paragraph.'),
  num(`Upload the ${N} files to war-channel/episodes/01-first-americans-japan/voice/ in the GitHub repository.`),
  h2('Voice settings'),
  bul('A male narrator: the voice made from the prompt in war-channel/episodes/01-first-americans-japan/voice.md (calm, low, British, late fifties). Use exactly the same voice and settings for the whole video, and keep this voice for future videos.'),
  bul('Voice: a calm, low, clear documentary narrator. Serious, never excited.'),
  bul('Speed: start at the default. If it sounds rushed, slow it slightly (for example 0.95) and keep the same speed for every section.'),
  bul('Consistency: if your tool has a "stability" setting, set it fairly high so the voice does not change between sections.'),
  bul('Emotion: keep it restrained. Turn down any "style" or "exaggeration" setting. The people in the story carry the feeling.'),
  bul('Format: MP3 at the highest quality your tool offers.'),
  h2('What is already done for the AI'),
  bul('Every number, year and date is written out in words, so the AI reads them the way a person would.'),
  bul('There are no brackets, three dots or stage directions inside the shaded boxes; the pauses are in the directions for each section.'),
  bul('When the script uses someone\'s own words, the sentence before says so ("These are her words", "he wrote"). Leave a short pause before and after the quoted words.'),
  bul('The two subscribe asks, at the end of section 05 and the end of section 12, are part of the script on purpose. There is no ask in the first nine minutes.'),
  bul(`Save each section as its own file, named 01.mp3 to ${pad(N)}.mp3, in the order of this script. One long recording also works: say so and it will be cut into sections.`),
  h2('Words to listen for'),
  new Paragraph({ spacing: { after: 160, line: 276 }, children: [new TextRun({ text: 'These are the words an AI voice is most likely to say wrong. Japanese names take an even weight on every syllable; the capitals only show where an English speaker should lean slightly. If a word comes out wrong, type it the way the last column shows and generate that section again. The one marked as a best guess is a surname I could not hear said aloud.', font: F, color: GREY, size: 22 })] }),
  table,
];

const boxed = (t, first) => new Paragraph({
  border: { left: { style: BorderStyle.SINGLE, color: BLUE, size: 24, space: 12 } },
  shading: { type: ShadingType.CLEAR, fill: 'EEF3F7', color: 'auto' },
  spacing: { after: 180, before: first ? 120 : 0, line: 336 }, indent: { left: 240, right: 240 },
  children: [new TextRun({ text: t, font: F, color: INK, size: 25 })],
});
const bodyParts = [];
let check = 0;
sections.forEach((s, k) => {
  const ps = paras.slice(starts[k], k + 1 < N ? starts[k + 1] : paras.length);
  const w = ps.reduce((a, p) => a + words(p), 0); check += w;
  bodyParts.push(
    new Paragraph({ children: [new PageBreak()] }),
    new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: `${pad(k + 1)}  ${s[0]}`, font: F })] }),
    new Paragraph({ spacing: { after: 160, line: 276 }, children: [
      new TextRun({ text: 'Save as: ', font: F, bold: true, color: GREY, size: 20 }), new TextRun({ text: `${pad(k + 1)}.mp3`, font: F, color: GREY, size: 20 }),
      new TextRun({ text: `     Length: ${len(w)}`, font: F, color: GREY, size: 20 })] }),
    new Paragraph({ spacing: { after: 240, line: 276 }, children: [
      new TextRun({ text: 'How to read it (do not paste): ', font: F, bold: true, italics: true, color: GREY, size: 20 }),
      new TextRun({ text: s[2], font: F, italics: true, color: GREY, size: 20 })] }),
    ...ps.map((p, i) => boxed(p, i === 0)),
  );
  console.log(pad(k + 1), s[0].padEnd(28), String(w).padStart(4), len(w));
});
if (check !== total) throw new Error('word mismatch');
console.log('total', total);

const doc = new Document({
  creator: 'Seen From the Other Side', title: 'Voiceover script: ' + TITLE,
  styles: {
    default: {
      document: { run: { font: F, size: 22 } },
      title: { run: { font: F, size: 56, bold: true, color: INK }, paragraph: { spacing: { before: 0, after: 120 }, keepNext: true } },
      heading1: { run: { font: F, size: 32, bold: true, color: BLUE }, paragraph: { spacing: { before: 0, after: 100 }, keepNext: true } },
      heading2: { run: { font: F, size: 26, bold: true, color: INK }, paragraph: { spacing: { before: 280, after: 120 }, keepNext: true } },
    },
  },
  numbering: { config: [
    { reference: 'steps', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
    { reference: 'dots', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
  ] },
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } } },
    headers: { default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: 'Video 1 voiceover script', font: F, color: GREY, size: 18 })] })] }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [
      new TextRun({ text: 'Page ', font: F, color: GREY, size: 18 }), new TextRun({ children: [PageNumber.CURRENT], font: F, color: GREY, size: 18 }),
      new TextRun({ text: ' of ', font: F, color: GREY, size: 18 }), new TextRun({ children: [PageNumber.TOTAL_PAGES], font: F, color: GREY, size: 18 })] })] }) },
    children: [...front, ...bodyParts],
  }],
});
Packer.toBuffer(doc).then(b => fs.writeFileSync(out, b));
