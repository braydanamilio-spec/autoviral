export type Visual = 'terminal' | 'bigNumber' | 'bars' | 'grid' | 'compare' | 'stamp' | 'checklist' | 'question';

export interface Scene {
  visual: Visual;
  narration: string;       // one short sentence, spoken
  caption?: string;        // on-screen subtitle (defaults to narration)
  bigNumber?: string;
  data?: Record<string, unknown>;
}
export interface Step { title: string; scenes: Scene[] }
export interface Script {
  id: string;
  lang: string;
  topic: string;
  sources: string[];       // URLs for news-based videos
  title: string;
  description: string;
  tags: string[];
  hook: Scene;
  interrupt: Scene;
  steps: Step[];
  midQuestion: Scene;
  recap: Scene;
  cliffhanger: Scene;
}
export interface Idea { topic: string; angle: string; kind: 'tool' | 'news'; sources: string[] }
