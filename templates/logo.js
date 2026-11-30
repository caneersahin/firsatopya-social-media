// Fırsatopya logo işareti (kupon). size: px
window.LOGO = (size) => `<svg width="${size}" height="${size}" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="#16306f"/><rect x="16" y="12" width="34" height="24" rx="5" fill="#fff" opacity=".28" transform="rotate(-10 33 24)"/><path d="M12 24h40v6a4 4 0 0 0 0 8v6H12v-6a4 4 0 0 0 0-8z" fill="#fff"/><text x="32" y="40" text-anchor="middle" font-family="PJS, sans-serif" font-weight="800" font-size="15" fill="#fbbf24">%</text><path d="M50 8l1.6 3.4L55 13l-3.4 1.6L50 18l-1.6-3.4L45 13l3.4-1.6z" fill="#fbbf24"/></svg>`;
window.WORDMARK = (px) => `<span style="font-size:${px}px;font-weight:800;letter-spacing:-0.03em">Fırsat<span style="color:#fbbf24">opya</span></span>`;
window.ICON = {
  bookmark: (c,f='none',s=34) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="${f}" stroke="${c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m19 21-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16z"/></svg>`,
  search: (c,s=34) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>`,
  bell: (c,s=40) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>`,
  arrow: (c,s=30) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>`,
  clock: (c,s=30) => `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>`,
};
window.esc = (s) => String(s ?? '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
window.lines = (arr) => (arr||[]).map(esc).join('<br>');
