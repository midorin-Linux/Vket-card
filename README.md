# vket-card

Vket Real 2026 Winter 用の電子名刺(スマホで見せる・QRで読み取ってもらう前提の1ページ静的サイト)。
Astro + TypeScript + 素のCSS。オフライン対応(PWA)、クライアントJSは WakeLock と SW 登録のみ。

## セットアップ

```sh
pnpm install
pnpm dev        # 開発サーバー
pnpm build      # dist/ に出力
pnpm preview    # ビルド結果の確認(Service Worker はこちらで動作確認する)
```

Node.js 22.23.4 以上、pnpm 12。型チェックは `pnpm exec astro check`。

## 内容の編集 (`src/data/profile.ts`)

掲載内容はすべて `src/data/profile.ts` に集約。

- `site`: 名刺の公開URL(OGP・canonical に使われる)
- `name` / `tagline`: 表示名と一言紹介
- `site` の URL を指すQRコードをページ下部に表示する(ビルド時に生成、実行時の生成なし)
- `links`: アイコンのみのリンク(GitHub / Hugging Face / X)。**`url` が空文字のリンクは表示されない**。アイコンは `LinkList.astro` が `simple-icons` から読む

### 画像

- 背景: `src/assets/VRChat_2026-12-18_23-23-47.624_2160x3840.png`(ビルド時に AVIF/WebP へ最適化。全面表示し、下側だけ暗くして左下に名前を重ねる)
- アイコン / OGP / favicon: `public/icons/*`, `public/og.png`, `public/favicon.ico`, `public/apple-touch-icon.png`
- 名前・紹介文や元画像を変えたら `python scripts/gen-images.py`(要 Pillow)でアイコン・OGP を再生成できる。名前と紹介文はスクリプト冒頭の定数にも書いてあるので `profile.ts` と揃えること。

## Cloudflare Pages へのデプロイ

1. GitHub にリポジトリを push する
2. Cloudflare ダッシュボード → Workers & Pages → Create → Pages → Connect to Git でこのリポジトリを選ぶ
3. ビルド設定
   - Framework preset: Astro(または None)
   - Build command: `pnpm build`
   - Build output directory: `dist`
   - 環境変数: `NODE_VERSION` = `24`
4. Save and Deploy。以降は push のたびに自動デプロイされる

`public/_headers` で `sw.js` を no-cache にしている。

### カスタムドメイン (`card.suwako.me`)

1. Pages プロジェクト → Custom domains → Set up a custom domain → `card.suwako.me`
2. `suwako.me` が Cloudflare の DNS で管理されていれば、CNAME(`card` → `<project>.pages.dev`)が自動で作られる。別の DNS の場合は、その CNAME を手動で追加する
3. 証明書の発行が終わると `https://card.suwako.me` で開ける。`profile.ts` の `site` と一致していることを確認する

## オフライン / PWA

`@vite-pwa/astro`(Workbox の generateSW)がビルド時に全ページ・画像・フォント・アイコンを precache する。
初回アクセス後は機内モードでも表示でき、ホーム画面に追加できる(manifest + 192/512/maskable アイコン)。

## 品質

CI(`.github/workflows/ci.yml`): `pnpm install --frozen-lockfile` → `astro check` → `pnpm build`。Dependabot は npm / github-actions を週次。

### Lighthouse(モバイル)

`pnpm preview` に対して Lighthouse 13.9.0 をモバイル既定設定で実行した結果(2026-12-18、ローカル)。
本番(Cloudflare Pages)での再計測はデプロイ後に行うこと。

| Performance | Accessibility | Best Practices | SEO |
| --- | --- | --- | --- |
| 100 | 100 | 100 | 100 |

なお Lighthouse 13 には PWA カテゴリがないため、installable 要件は manifest の内容と Service Worker の登録状態を DevTools(Application タブ)で確認すること。
