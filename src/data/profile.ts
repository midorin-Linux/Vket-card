// 掲載内容はすべてここ。url が空文字のリンクは表示されない。
export type LinkIcon = 'github' | 'huggingface' | 'x';

export interface ProfileLink {
  label: string; // アイコンのみ表示のため aria-label に使う
  url: string;
  icon: LinkIcon;
}

export const profile = {
  site: 'https://card.suwako.me', // canonical / OGP 用
  name: 'やぁーさ',
  tagline: '学生趣味開発者 / 境目無き知性',
  links: [
    { label: 'X', url: 'https://x.com/midorin_proj', icon: 'x' },
    { label: 'GitHub', url: 'https://github.com/midorin-Linux', icon: 'github' },
    { label: 'Hugging Face', url: 'https://huggingface.co/midorin-Linux', icon: 'huggingface' },
  ] satisfies ProfileLink[],
};

export const visibleLinks = profile.links.filter((l) => l.url);
