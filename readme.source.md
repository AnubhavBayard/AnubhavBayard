<img src="./assets/autumn-street.webp" width="100%" alt="Pixel art of a figure in a red kimono with an umbrella outside a Japanese tea shop, autumn leaves falling">

```aura width=846 height=380
<div style={{ position: 'relative', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', width: '100%', height: '100%', background: '#08080d', borderRadius: 20, overflow: 'hidden', fontFamily: 'Inter' }}>
  <style>{`
    @keyframes orb-a { 0%, 100% { transform: translate(0, 0); opacity: 0.6; } 50% { transform: translate(28px, -22px); opacity: 0.95; } }
    @keyframes orb-b { 0%, 100% { transform: translate(0, 0); opacity: 0.55; } 50% { transform: translate(-22px, 18px); opacity: 0.85; } }
    @keyframes ring { 0%, 100% { opacity: 0.06; } 50% { opacity: 0.2; } }
    @keyframes spin { to { transform: rotate(360deg); } }
    #o1 { animation: orb-a 9s ease-in-out infinite; }
    #o2 { animation: orb-b 11s ease-in-out infinite 0.8s; }
    #o3 { animation: orb-a 8s ease-in-out infinite 2s; }
    #o4 { animation: orb-b 13s ease-in-out infinite 0.4s; }
    #o5 { animation: orb-a 7s ease-in-out infinite 1.2s; }
    #r1 { animation: ring 8s ease-in-out infinite; }
    #r2 { animation: ring 8s ease-in-out infinite 1.4s; }
    #r3 { animation: ring 8s ease-in-out infinite 2.8s; }
    #r4 { animation: ring 8s ease-in-out infinite 4.2s; }
    #dot { transform-origin: 423px 188px; animation: spin 20s linear infinite; }
    @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
  `}</style>
  <svg width="846" height="380" viewBox="0 0 846 380" style={{ position: 'absolute', top: 0, left: 0 }}>
    <defs>
      <radialGradient id="g1" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(108,195,130,0.55)" />
        <stop offset="100%" stopColor="rgba(108,195,130,0)" />
      </radialGradient>
      <radialGradient id="g2" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(230,100,115,0.5)" />
        <stop offset="100%" stopColor="rgba(230,100,115,0)" />
      </radialGradient>
      <radialGradient id="g3" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(195,155,255,0.35)" />
        <stop offset="100%" stopColor="rgba(195,155,255,0)" />
      </radialGradient>
      <radialGradient id="g4" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(255,195,110,0.3)" />
        <stop offset="100%" stopColor="rgba(255,195,110,0)" />
      </radialGradient>
      <radialGradient id="g5" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(80,160,220,0.32)" />
        <stop offset="100%" stopColor="rgba(80,160,220,0)" />
      </radialGradient>
    </defs>
    <ellipse id="o1" cx="110" cy="325" rx="280" ry="210" fill="url(#g1)" />
    <ellipse id="o2" cx="750" cy="70" rx="250" ry="200" fill="url(#g2)" />
    <ellipse id="o3" cx="670" cy="350" rx="220" ry="170" fill="url(#g3)" />
    <ellipse id="o4" cx="200" cy="55" rx="200" ry="160" fill="url(#g4)" />
    <ellipse id="o5" cx="420" cy="365" rx="190" ry="135" fill="url(#g5)" />
    <circle id="r1" cx="423" cy="188" r="62" fill="none" stroke="#fff" strokeWidth="0.7" opacity="0.1" />
    <circle id="r2" cx="423" cy="188" r="118" fill="none" stroke="#fff" strokeWidth="0.7" opacity="0.1" />
    <circle id="r3" cx="423" cy="188" r="190" fill="none" stroke="#fff" strokeWidth="0.7" opacity="0.1" />
    <circle id="r4" cx="423" cy="188" r="275" fill="none" stroke="#fff" strokeWidth="0.7" opacity="0.1" />
    <circle id="dot" cx="148" cy="188" r="2.5" fill="rgba(255,255,255,0.6)" />
  </svg>
  <span style={{ fontSize: 66, fontWeight: 700, color: '#ffffff', letterSpacing: -2.5, lineHeight: 1 }}>Anubhav Bayard</span>
  <span style={{ fontSize: 13, color: 'rgba(255,255,255,0.62)', marginTop: 20, letterSpacing: 5, textTransform: 'uppercase' }}>full stack · ai · open source</span>
  <div style={{ display: 'flex', gap: 8, marginTop: 30 }}>
    {['scalable web', 'clean architecture', 'rag'].map((t) => (
      <span style={{ padding: '6px 16px', background: 'rgba(255,255,255,0.05)', color: 'rgba(255,255,255,0.78)', borderRadius: 100, fontSize: 12, border: '1px solid rgba(255,255,255,0.13)', letterSpacing: 0.8 }}>{t}</span>
    ))}
  </div>
</div>
```

```aura width=846 height=232
<div style={{ position: 'relative', display: 'flex', gap: 16, width: '100%', height: '100%', fontFamily: 'Inter' }}>
  <style>{`
    @keyframes orb-a { 0%, 100% { transform: translate(0, 0); opacity: 0.6; } 50% { transform: translate(20px, -14px); opacity: 0.95; } }
    @keyframes orb-b { 0%, 100% { transform: translate(0, 0); opacity: 0.55; } 50% { transform: translate(-16px, 12px); opacity: 0.85; } }
    @keyframes ring { 0%, 100% { opacity: 0.07; } 50% { opacity: 0.22; } }
    @keyframes drift { 0%, 100% { transform: translateX(-14px); } 50% { transform: translateX(14px); } }
    @keyframes neon { 0%, 100% { opacity: 0.25; } 45% { opacity: 0.9; } 50% { opacity: 0.4; } 55% { opacity: 0.95; } }
    @keyframes blink { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
    @keyframes road { from { transform: translateY(0); opacity: 0; } to { transform: translateY(62px); opacity: 0.9; } }
    @keyframes rain { to { stroke-dashoffset: -160; } }
    #o1 { animation: orb-a 8s ease-in-out infinite; }
    #o2 { animation: orb-b 10s ease-in-out infinite 1s; }
    #o3 { animation: orb-a 7s ease-in-out infinite 2s; }
    #r1 { animation: ring 7s ease-in-out infinite; }
    #r2 { animation: ring 7s ease-in-out infinite 2s; }
    #r3 { animation: ring 7s ease-in-out infinite 3.5s; }
    .ridge { animation: drift 16s ease-in-out infinite; }
    .neon { animation: neon 6s ease-in-out infinite; }
    .road { animation: road 4s cubic-bezier(0.55, 0, 0.9, 0.5) infinite; }
    .rain { animation: rain 5s linear infinite; }
    #cursor { animation: blink 1.1s step-end infinite; }
    @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
  `}</style>

  <svg width="846" height="232" viewBox="0 0 846 232" style={{ position: 'absolute', top: 0, left: 0 }}>
    <defs>
      <clipPath id="card"><rect width="610" height="232" rx="16" /></clipPath>
      <clipPath id="tile"><rect width="220" height="108" rx="16" /></clipPath>
      <radialGradient id="g1" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(108,195,130,0.6)" />
        <stop offset="100%" stopColor="rgba(108,195,130,0)" />
      </radialGradient>
      <radialGradient id="g2" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(230,100,115,0.5)" />
        <stop offset="100%" stopColor="rgba(230,100,115,0)" />
      </radialGradient>
      <radialGradient id="g3" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(195,155,255,0.5)" />
        <stop offset="100%" stopColor="rgba(195,155,255,0)" />
      </radialGradient>
        <linearGradient id="rock" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#8f1d2c" />
          <stop offset="45%" stopColor="#3d0c16" />
          <stop offset="100%" stopColor="#10060b" />
        </linearGradient>
        <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor="rgba(8,8,13,0.88)" />
          <stop offset="45%" stopColor="rgba(8,8,13,0.5)" />
          <stop offset="100%" stopColor="rgba(8,8,13,0)" />
        </linearGradient>
      <radialGradient id="g4" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(140,110,255,0.75)" />
        <stop offset="100%" stopColor="rgba(140,110,255,0)" />
      </radialGradient>
      <radialGradient id="g5" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(60,190,200,0.5)" />
        <stop offset="100%" stopColor="rgba(60,190,200,0)" />
      </radialGradient>
    </defs>
    <g clipPath="url(#card)">
      <rect width="610" height="232" fill="#08080d" />
      {[[0, 88, 74], [1, 126, 70], [2, 168, 66], [3, 212, 60]].map(([n, base, amp]) => {
        const y = (x) => base - amp * (0.6 * (1 - Math.abs(Math.sin(x * 0.011 + n * 1.9))) + 0.27 * (1 - Math.abs(Math.sin(x * 0.031 + n * 4.1))) + 0.13 * (1 - Math.abs(Math.sin(x * 0.083 + n * 2.7))));
        const line = (dy, k) => Array.from({ length: 129 }, (_, i) => (i ? 'L' : 'M') + (i * 5 - 15) + ' ' + (y(i * 5 - 15 + dy * k) + dy).toFixed(1)).join('');
        return (
          <g class="ridge" style={{ animationDelay: -n * 5 + 's' }}>
            <path d={line(0, 0) + 'L625 240L-15 240Z'} fill="url(#rock)" opacity={0.6 + n * 0.12} />
            <path d={line(0, 0)} fill="none" stroke="#ff6b6b" strokeWidth="0.9" opacity="0.55" />
            {[7, 15, 24, 34].map((dy) => <path d={line(dy, 1.4)} fill="none" stroke="#e0454f" strokeWidth="0.6" opacity={0.32 - dy * 0.006} />)}
          </g>
        );
      })}
      <rect width="610" height="232" fill="url(#shade)" />
      {[[205, 372, 150], [204, 388, 172], [30, 410, 206]].map(([x1, x2, y], i) => <path class="neon" d={`M${x1} ${y}H${x2}`} stroke="#b45cff" strokeWidth="1.6" opacity="0.6" style={{ animationDelay: -i * 2 + 's' }} />)}
      <ellipse id="o1" cx="40" cy="195" rx="140" ry="115" fill="url(#g1)" />
      <ellipse id="o2" cx="400" cy="40" rx="140" ry="110" fill="url(#g2)" />
      <ellipse id="o3" cx="300" cy="210" rx="130" ry="95" fill="url(#g3)" />
      <circle id="r1" cx="180" cy="116" r="42" fill="none" stroke="#fff" strokeWidth="0.7" opacity="0.1" />
      <circle id="r2" cx="180" cy="116" r="72" fill="none" stroke="#fff" strokeWidth="0.7" opacity="0.1" />
      <circle id="r3" cx="180" cy="116" r="110" fill="none" stroke="#fff" strokeWidth="0.7" opacity="0.1" />
      <rect id="cursor" x="176" y="173" width="8" height="1.5" fill="#fff" />
    </g>
    <g transform="translate(626 0)"><g clipPath="url(#tile)">
        <rect width="220" height="108" fill="#0b0a1c" />
        <ellipse cx="110" cy="44" rx="130" ry="46" fill="url(#g4)" />
        <path d="M0 14L34 30L62 26L92 45H0Z M220 8L190 27L160 24L128 45H220Z" fill="#1a1740" />
        <rect y="45" width="220" height="63" fill="#0c0b22" />
        {Array.from({ length: 15 }, (_, i) => <path d={`M${110 + (i - 7) * 4} 45L${110 + (i - 7) * 46} 108`} stroke="#6f7bff" strokeWidth="0.8" opacity="0.45" />)}
        {[0, 1, 2, 3, 4, 5].map((i) => <path class="road" d="M0 45H220" stroke="#7fd4ff" strokeWidth="0.9" opacity="0.5" style={{ animationDelay: (-i * 4) / 6 + 's' }} />)}
        <rect width="220" height="108" fill="rgba(8,8,13,0.42)" />
    </g></g>
    <g transform="translate(626 124)"><g clipPath="url(#tile)">
        <rect width="220" height="108" fill="#070a1a" />
        {Array.from({ length: 44 }, (_, i) => {
          const r = (k) => { const v = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return v - Math.floor(v); };
          return <path class="rain" d={`M${2 + i * 5} 0V108`} stroke={['#3b4bff', '#7a3cff', '#2f8dff', '#37c8b4'][Math.floor(r(1) * 4)]} strokeWidth={(0.8 + r(2) * 2.4).toFixed(1)} strokeDasharray={`${Math.round(30 + r(3) * 70)} ${Math.round(130 - r(3) * 70)}`} strokeDashoffset={Math.round(r(4) * 160)} opacity={(0.25 + r(5) * 0.5).toFixed(2)} style={{ animationDuration: (4 + r(6) * 7).toFixed(1) + 's' }} />;
        })}
        <ellipse cx="110" cy="46" rx="60" ry="50" fill="url(#g5)" />
        <rect width="220" height="108" fill="rgba(8,8,13,0.5)" />
    </g></g>
  </svg>

  <div style={{ display: 'flex', flexDirection: 'column', justifyContent: 'center', width: 610, paddingLeft: 30 }}>
      <span style={{ fontSize: 11, color: 'rgba(255,255,255,0.6)', letterSpacing: 3, textTransform: 'uppercase', marginBottom: 12 }}>about</span>
      <span style={{ fontSize: 25, fontWeight: 700, color: '#ffffff', lineHeight: 1.3 }}>Do the work.</span>
      <span style={{ fontSize: 25, fontWeight: 700, color: '#ffffff', lineHeight: 1.3 }}>Do it well.</span>
      <span style={{ fontSize: 14, color: 'rgba(255,255,255,0.7)', marginTop: 14 }}>{'> never stop growing'}</span>
  </div>

  <div style={{ display: 'flex', flexDirection: 'column', gap: 16, width: 220 }}>
    <div style={{ position: 'relative', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', width: 220, height: 108 }}>
      <span style={{ fontSize: 30 }}>🎯</span>
      <span style={{ fontSize: 11, color: 'rgba(255,255,255,0.85)', letterSpacing: 2, textTransform: 'uppercase', marginTop: 8 }}>system design</span>
    </div>
    <div style={{ position: 'relative', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', width: 220, height: 108 }}>
      <span style={{ fontSize: 30 }}>⭐</span>
      <span style={{ fontSize: 11, color: 'rgba(255,255,255,0.85)', letterSpacing: 2, textTransform: 'uppercase', marginTop: 8 }}>open to collabs</span>
    </div>
  </div>
</div>
```

```aura width=846 height=184
<div style={{ position: 'relative', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', width: '100%', height: '100%', background: '#08080d', borderRadius: 20, overflow: 'hidden', fontFamily: 'Inter' }}>
  <style>{`
    @keyframes orb-a { 0%, 100% { transform: translate(0, 0); opacity: 0.55; } 50% { transform: translate(18px, -14px); opacity: 0.85; } }
    @keyframes orb-b { 0%, 100% { transform: translate(0, 0); opacity: 0.5; } 50% { transform: translate(-14px, 10px); opacity: 0.8; } }
    #o1 { animation: orb-a 10s ease-in-out infinite; }
    #o2 { animation: orb-b 12s ease-in-out infinite 1s; }
    #o3 { animation: orb-a 9s ease-in-out infinite 2.5s; }
    #o4 { animation: orb-b 11s ease-in-out infinite 0.5s; }
    @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }
  `}</style>
  <svg width="846" height="184" viewBox="0 0 846 184" style={{ position: 'absolute', top: 0, left: 0 }}>
    <defs>
      <radialGradient id="g1" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(108,195,130,0.42)" />
        <stop offset="100%" stopColor="rgba(108,195,130,0)" />
      </radialGradient>
      <radialGradient id="g2" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(230,100,115,0.38)" />
        <stop offset="100%" stopColor="rgba(230,100,115,0)" />
      </radialGradient>
      <radialGradient id="g3" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(80,160,220,0.34)" />
        <stop offset="100%" stopColor="rgba(80,160,220,0)" />
      </radialGradient>
      <radialGradient id="g4" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stopColor="rgba(195,155,255,0.3)" />
        <stop offset="100%" stopColor="rgba(195,155,255,0)" />
      </radialGradient>
    </defs>
    <ellipse id="o1" cx="85" cy="150" rx="170" ry="125" fill="url(#g1)" />
    <ellipse id="o2" cx="772" cy="50" rx="160" ry="125" fill="url(#g2)" />
    <ellipse id="o3" cx="680" cy="160" rx="150" ry="115" fill="url(#g3)" />
    <ellipse id="o4" cx="190" cy="40" rx="140" ry="105" fill="url(#g4)" />
  </svg>
  <span style={{ fontSize: 11, color: 'rgba(255,255,255,0.6)', letterSpacing: 4, textTransform: 'uppercase', marginBottom: 20 }}>stack</span>
  <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10, justifyContent: 'center', width: 796 }}>
    {['TypeScript', 'JavaScript', 'Python', 'React', 'Next.js', 'Tailwind', 'Node.js', 'Express', 'FastAPI', 'PostgreSQL', 'Supabase', 'Docker', 'Hugging Face', 'scikit-learn'].map((t) => (
      <span style={{ padding: '8px 18px', background: 'rgba(255,255,255,0.05)', color: 'rgba(255,255,255,0.78)', borderRadius: 100, fontSize: 13, border: '1px solid rgba(255,255,255,0.13)', letterSpacing: 0.4 }}>{t}</span>
    ))}
  </div>
</div>
```

```aura width=124 height=44 link="https://portfolio-plum-nine-t83py48y94.vercel.app/" inline align=center
<SocialMediaButton
  icon="https://cdn.simpleicons.org/vercel/ffffff"
  text="Portfolio"
  backgroundColor="#141414"
  width={124}
  height={44}
  gradientStops={[
    { offset: '0%', color: '#ffffff' },
    { offset: '10%', color: '#111111' },
    { offset: '50%', color: '#eeeeee' },
    { offset: '60%', color: '#ffffff' },
    { offset: '80%', color: '#111111' },
    { offset: '100%', color: '#555555' },
  ]}
/>
```

```aura width=134 height=44 link="https://x.com/anubhavbayard" inline align=center
<SocialMediaButton
  icon="https://cdn.simpleicons.org/x/ffffff"
  text="X / Twitter"
  backgroundColor="#141414"
  width={134}
  height={44}
  gradientStops={[
    { offset: '0%', color: '#ffffff' },
    { offset: '10%', color: '#111111' },
    { offset: '50%', color: '#eeeeee' },
    { offset: '60%', color: '#26A5E4' },
    { offset: '80%', color: '#111111' },
    { offset: '100%', color: '#555555' },
  ]}
/>
```

```aura width=130 height=44 link="https://instagram.com/anubhavbayard" inline align=center
<SocialMediaButton
  icon="https://cdn.simpleicons.org/instagram/FF5C8A"
  text="Instagram"
  backgroundColor="#2b0a1c"
  width={130}
  height={44}
  gradientStops={[
    { offset: '0%', color: '#ffffff' },
    { offset: '10%', color: '#111111' },
    { offset: '50%', color: '#eeeeee' },
    { offset: '60%', color: '#FF0069' },
    { offset: '80%', color: '#111111' },
    { offset: '100%', color: '#555555' },
  ]}
/>
```

```aura width=104 height=44 link="mailto:letsmailanu.10@gmail.com" inline align=center
<SocialMediaButton
  icon="https://cdn.simpleicons.org/gmail/EA4335"
  text="Email"
  backgroundColor="#2b0a0a"
  width={104}
  height={44}
  gradientStops={[
    { offset: '0%', color: '#ffffff' },
    { offset: '10%', color: '#111111' },
    { offset: '50%', color: '#eeeeee' },
    { offset: '60%', color: '#EA4335' },
    { offset: '80%', color: '#111111' },
    { offset: '100%', color: '#555555' },
  ]}
/>
```
