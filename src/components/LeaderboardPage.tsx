import { useEffect, useMemo, useRef, useState } from "react";
import type { CSSProperties, PointerEvent, RefObject } from "react";
import { ArrowRight, BookOpen, Crown, Flame, LogIn, Trophy } from "lucide-react";
import "./leaderboard.css";

type Period = "week" | "month" | "all";

type Learner = {
  id: string;
  name: string;
  color: string;
  level: string;
  streak: number;
  lessons: number;
  xp: number;
  move: number;
  avatarUrl?: string;
  me?: boolean;
};

const PERIODS: { id: Period; label: string }[] = [
  { id: "week", label: "Tuần này" },
  { id: "month", label: "Tháng này" },
  { id: "all", label: "Mọi thời gian" },
];

/** XP của người học hiện tại được tính từ dữ liệu đang có trên máy/tài khoản. */
export const XP_PER_SENTENCE = 10;
export const XP_PER_STREAK_DAY = 20;

// Dữ liệu mẫu để xem giao diện. Thay bằng API bảng xếp hạng khi backend sẵn sàng.
const DEMO: (Omit<Learner, "xp" | "move" | "id"> & { xp: Record<Period, number>; move: Record<Period, number> })[] = [
  { name: "Minh Anh", color: "#e0824f", level: "B2", streak: 30, lessons: 62, xp: { week: 3520, month: 11928, all: 84210 }, move: { week: 0, month: 1, all: 0 } },
  { name: "Lan Phương", color: "#6b8fd6", level: "B1", streak: 12, lessons: 48, xp: { week: 2840, month: 14784, all: 79120 }, move: { week: 1, month: 0, all: 2 } },
  { name: "Tuấn Khang", color: "#9b7ad8", level: "A2", streak: 7, lessons: 39, xp: { week: 2415, month: 9198, all: 61540 }, move: { week: -1, month: 2, all: -1 } },
  { name: "Hoàng Nam", color: "#3fa38a", level: "B1", streak: 9, lessons: 35, xp: { week: 2190, month: 8295, all: 52310 }, move: { week: 2, month: 0, all: 1 } },
  { name: "Ngọc Hân", color: "#d66b8f", level: "A2", streak: 5, lessons: 30, xp: { week: 1975, month: 7224, all: 40980 }, move: { week: -1, month: -2, all: 0 } },
  { name: "Quốc Bảo", color: "#5b9bd5", level: "B2", streak: 14, lessons: 28, xp: { week: 1860, month: 10143, all: 88450 }, move: { week: 0, month: 3, all: 0 } },
  { name: "Thu Trang", color: "#c9a23a", level: "A1", streak: 3, lessons: 24, xp: { week: 1720, month: 5480, all: 28760 }, move: { week: 4, month: 1, all: -2 } },
  { name: "Đức Huy", color: "#7a8fa3", level: "B1", streak: 6, lessons: 21, xp: { week: 1540, month: 7812, all: 64020 }, move: { week: -3, month: 2, all: 1 } },
  { name: "Vy Nguyễn", color: "#4fb06e", level: "A2", streak: 2, lessons: 18, xp: { week: 1385, month: 4920, all: 30410 }, move: { week: 1, month: -1, all: 0 } },
  { name: "Khánh Linh", color: "#b06fc4", level: "A2", streak: 4, lessons: 16, xp: { week: 1290, month: 6468, all: 47830 }, move: { week: 0, month: 0, all: 3 } },
];

const PODIUM = [
  { place: 1, tone: "silver", title: "Á quân" },
  { place: 0, tone: "gold", title: "Nhà vô địch" },
  { place: 2, tone: "bronze", title: "Hạng ba" },
] as const;

type Props = {
  user: { name: string; avatarUrl?: string | null } | null;
  completedSentences: number;
  completedLessons: number;
  streak: number;
  level: string;
  onLogin: () => void;
  onStart: () => void;
};

const fmt = (value: number) => Math.round(value).toLocaleString("vi-VN");
const prefersReducedMotion = () => typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/** Số đếm từ 0 lên giá trị cuối, chạy lại mỗi lần component được mount. */
function CountUp({ value, delay = 0, duration = 1300 }: { value: number; delay?: number; duration?: number }) {
  const [shown, setShown] = useState(() => (prefersReducedMotion() ? value : 0));
  useEffect(() => {
    if (prefersReducedMotion()) { setShown(value); return; }
    let frame = 0;
    const timer = window.setTimeout(() => {
      const start = performance.now();
      const step = (now: number) => {
        const progress = Math.min(1, (now - start) / duration);
        setShown(value * (1 - Math.pow(1 - progress, 4)));
        if (progress < 1) frame = requestAnimationFrame(step);
      };
      frame = requestAnimationFrame(step);
    }, delay);
    return () => { window.clearTimeout(timer); cancelAnimationFrame(frame); };
  }, [value, delay, duration]);
  return <>{fmt(shown)}</>;
}

/** Thời gian còn lại tới 23:59:59 Chủ nhật (giờ máy), cập nhật mỗi giây. */
function useWeekCountdown() {
  const [now, setNow] = useState(() => Date.now());
  useEffect(() => {
    const timer = window.setInterval(() => setNow(Date.now()), 1000);
    return () => window.clearInterval(timer);
  }, []);
  const end = new Date(now);
  end.setDate(end.getDate() + ((7 - end.getDay()) % 7));
  end.setHours(23, 59, 59, 999);
  const left = Math.max(0, Math.floor((end.getTime() - now) / 1000));
  const pad = (value: number) => String(value).padStart(2, "0");
  return { days: Math.floor(left / 86400), hours: pad(Math.floor((left % 86400) / 3600)), minutes: pad(Math.floor((left % 3600) / 60)), seconds: pad(left % 60) };
}

/** Pháo giấy bắn từ hai cạnh của sân khấu, tự dọn khi rơi hết. */
function useStageConfetti(canvasRef: RefObject<HTMLCanvasElement | null>, trigger: string, amount: number) {
  useEffect(() => {
    const canvas = canvasRef.current;
    const context = canvas?.getContext("2d");
    if (!canvas || !context || prefersReducedMotion()) return;
    const ratio = Math.min(window.devicePixelRatio || 1, 1.5);
    const width = canvas.clientWidth, height = canvas.clientHeight;
    canvas.width = Math.round(width * ratio);
    canvas.height = Math.round(height * ratio);
    context.setTransform(ratio, 0, 0, ratio, 0, 0);
    const colors = ["#2fa77a", "#ffc94d", "#f58f6c", "#8f7bea", "#5ec8ea", "#3bb489", "#f0a400"];
    const pieces = Array.from({ length: amount }, (_, index) => {
      const fromLeft = index % 2 === 0;
      return { x: fromLeft ? -10 : width + 10, y: height * 0.62, vx: (fromLeft ? 1 : -1) * (Math.random() * 9 + 4), vy: -(Math.random() * 11 + 6),
        w: Math.random() * 7 + 5, h: Math.random() * 4 + 3, rotation: Math.random() * 6, spin: Math.random() * 0.3 - 0.15, color: colors[index % colors.length], life: 1 };
    });
    let frame = 0, last = performance.now();
    const startTimer = window.setTimeout(() => {
      const tick = (now: number) => {
        const dt = Math.min(3, (now - last) / (1000 / 60)); last = now;
        context.clearRect(0, 0, width, height);
        let alive = 0;
        for (const piece of pieces) {
          if (piece.life <= 0 || piece.y > height + 30) continue;
          alive++;
          piece.vy += 0.32 * dt; piece.vx *= Math.pow(0.985, dt);
          piece.x += piece.vx * dt; piece.y += piece.vy * dt; piece.rotation += piece.spin * dt; piece.life -= 0.006 * dt;
          context.globalAlpha = Math.max(0, piece.life);
          context.save(); context.translate(piece.x, piece.y); context.rotate(piece.rotation); context.scale(1, Math.cos(piece.rotation * 3));
          context.fillStyle = piece.color; context.fillRect(-piece.w / 2, -piece.h / 2, piece.w, piece.h); context.restore();
        }
        context.globalAlpha = 1;
        if (alive) frame = requestAnimationFrame(tick); else context.clearRect(0, 0, width, height);
      };
      last = performance.now();
      frame = requestAnimationFrame(tick);
    }, 750);
    return () => { window.clearTimeout(startTimer); cancelAnimationFrame(frame); context.clearRect(0, 0, width, height); };
  }, [canvasRef, trigger, amount]);
}

function Avatar({ learner, className }: { learner: Learner; className: string }) {
  return (
    <span className={className} style={{ background: learner.color }} aria-hidden="true">
      {learner.avatarUrl ? <img src={learner.avatarUrl} alt="" /> : learner.name.charAt(0).toUpperCase()}
    </span>
  );
}

function Move({ value }: { value: number }) {
  if (value > 0) return <small className="lb-move is-up" aria-label={`Tăng ${value} hạng`}>▲ {value}</small>;
  if (value < 0) return <small className="lb-move is-down" aria-label={`Giảm ${-value} hạng`}>▼ {-value}</small>;
  return <small className="lb-move" aria-label="Giữ hạng">—</small>;
}

function tilt(event: PointerEvent<HTMLDivElement>) {
  if (event.pointerType !== "mouse") return;
  const box = event.currentTarget.getBoundingClientRect();
  const x = (event.clientX - box.left) / box.width, y = (event.clientY - box.top) / box.height;
  event.currentTarget.style.setProperty("--ry", `${(x - 0.5) * 16}deg`);
  event.currentTarget.style.setProperty("--rx", `${(0.5 - y) * 12}deg`);
  event.currentTarget.style.setProperty("--mx", `${x * 100}%`);
  event.currentTarget.style.setProperty("--my", `${y * 100}%`);
}
function untilt(event: PointerEvent<HTMLDivElement>) {
  event.currentTarget.style.setProperty("--ry", "0deg");
  event.currentTarget.style.setProperty("--rx", "0deg");
}

export function LeaderboardPage({ user, completedSentences, completedLessons, streak, level, onLogin, onStart }: Props) {
  const [period, setPeriod] = useState<Period>("week");
  const [bursts, setBursts] = useState(0);
  const countdown = useWeekCountdown();
  const canvasRef = useRef<HTMLCanvasElement>(null);
  useStageConfetti(canvasRef, `${period}-${bursts}`, bursts === 0 ? 120 : 60);

  const myXp = completedSentences * XP_PER_SENTENCE + streak * XP_PER_STREAK_DAY;
  const ranked = useMemo(() => {
    const me: Learner = { id: "me", name: user?.name ?? "Bạn", avatarUrl: user?.avatarUrl ?? undefined, color: "#228d68", level, streak, lessons: completedLessons, xp: myXp, move: 0, me: true };
    const others: Learner[] = DEMO.map((item, index) => ({ ...item, id: `demo-${index}`, xp: item.xp[period], move: item.move[period] }));
    return [...others, me].sort((a, b) => b.xp - a.xp);
  }, [period, user?.name, user?.avatarUrl, level, streak, completedLessons, myXp]);

  const myRank = ranked.findIndex(item => item.me) + 1;
  const ahead = myRank > 1 ? ranked[myRank - 2] : null;
  const gap = ahead ? ahead.xp - myXp + 1 : 0;
  const nextProgress = ahead ? Math.max(6, Math.min(100, (myXp / ahead.xp) * 100)) : 100;
  const top = ranked.slice(0, 3);
  const rest = ranked.slice(3, 10);
  const leaderXp = ranked[0]?.xp || 1;
  const periodIndex = PERIODS.findIndex(item => item.id === period);

  function choose(next: Period) {
    if (next === period) return;
    setPeriod(next);
    setBursts(count => count + 1);
  }

  return (
    <div className="lb-page page-enter">
      <section className="lb-stage" aria-labelledby="lb-title">
        <div className="lb-aurora" aria-hidden="true"><i /><i /><i /></div>
        <div className="lb-floor" aria-hidden="true" />
        <div className="lb-sparks" aria-hidden="true">{Array.from({ length: 18 }, (_, index) => <i key={index} style={{ "--i": index } as CSSProperties} />)}</div>
        <canvas ref={canvasRef} className="lb-confetti" aria-hidden="true" />

        <header className="lb-head">
          <span className="lb-eyebrow"><span className="lb-live" /> Đấu trường Hihi</span>
          <h1 id="lb-title">Bảng xếp hạng</h1>
          <p className="lb-countdown">
            Mùa tuần kết thúc sau
            <span><b>{countdown.days}</b> ngày <b>{countdown.hours}</b>:<b>{countdown.minutes}</b>:<b>{countdown.seconds}</b></span>
          </p>
          <div className="lb-tabs" role="tablist" aria-label="Khoảng thời gian" style={{ "--tab": periodIndex } as CSSProperties}>
            <span className="lb-tab-pill" aria-hidden="true" />
            {PERIODS.map(item => (
              <button key={item.id} type="button" role="tab" aria-selected={period === item.id} onClick={() => choose(item.id)}>{item.label}</button>
            ))}
          </div>
        </header>

        <div className="lb-podium" key={period}>
          <div className="lb-beam" aria-hidden="true" />
          {PODIUM.map(({ place, tone, title }, order) => {
            const learner = top[place];
            if (!learner) return null;
            return (
              <div key={learner.id} className={`lb-card is-${tone}${learner.me ? " is-me" : ""}`} style={{ "--d": `${[0.32, 0.12, 0.5][order]}s` } as CSSProperties}
                onPointerMove={tilt} onPointerLeave={untilt}>
                <div className="lb-card-body">
                  <div className="lb-card-avatar">
                    {place === 0 && <Crown className="lb-crown" size={38} fill="currentColor" aria-hidden="true" />}
                    <span className="lb-ring" aria-hidden="true" />
                    <Avatar learner={learner} className="lb-avatar" />
                  </div>
                  <div className="lb-card-face">
                    <span className="lb-shine" aria-hidden="true" />
                    <span className="lb-rank" aria-label={`Hạng ${place + 1}`}><span>{place + 1}</span></span>
                    <strong className="lb-name">{learner.me ? `${learner.name} (bạn)` : learner.name}</strong>
                    <span className="lb-xp"><CountUp value={learner.xp} delay={[600, 400, 800][order]} duration={1600} /> <small>XP</small></span>
                    <span className="lb-meta"><span><Flame size={12} /> {learner.streak} ngày</span><span><BookOpen size={12} /> {learner.lessons} bài</span></span>
                    <span className="lb-title">{title}</span>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </section>

      <section className="lb-list" aria-label="Hạng 4 đến 10" key={`list-${period}`}>
        <div className="lb-list-head"><span>Hạng · Học viên</span><span>XP</span></div>
        <ol>
          {rest.map((learner, index) => (
            <li key={learner.id} className={`lb-row${learner.me ? " is-me" : ""}`} style={{ "--d": `${0.7 + index * 0.07}s` } as CSSProperties}>
              <span className="lb-row-rank">{index + 4}</span>
              <Avatar learner={learner} className="lb-row-avatar" />
              <span className="lb-row-who">
                <strong>{learner.me ? `${learner.name} (bạn)` : learner.name}</strong>
                <small><Flame size={12} /> {learner.streak} ngày · {learner.level}</small>
                <span className="lb-bar"><i style={{ "--w": `${(learner.xp / leaderXp) * 100}%` } as CSSProperties} /></span>
              </span>
              <span className="lb-row-xp"><CountUp value={learner.xp} delay={700 + index * 70} duration={1100} /><Move value={learner.move} /></span>
            </li>
          ))}
        </ol>
        <p className="lb-note"><Trophy size={14} /> Mỗi câu hoàn thành +{XP_PER_SENTENCE} XP · mỗi ngày học liên tiếp +{XP_PER_STREAK_DAY} XP. Top 3 mỗi tuần nhận huy hiệu.</p>
      </section>

      <div className="lb-me" role="status">
        <span className="lb-me-rank">{myRank}</span>
        <span className="lb-me-avatar" aria-hidden="true">{user?.avatarUrl ? <img src={user.avatarUrl} alt="" /> : (user?.name ?? "B").charAt(0).toUpperCase()}</span>
        <span className="lb-me-who">
          <strong>{user ? `${user.name} · hạng ${myRank}` : "Bạn (khách)"}</strong>
          <small>{ahead ? `Còn ${fmt(gap)} XP để vượt ${ahead.name}` : "Bạn đang dẫn đầu bảng xếp hạng!"}</small>
          <span className="lb-me-bar"><i style={{ "--w": `${nextProgress}%` } as CSSProperties} /></span>
        </span>
        {user ? (
          <button type="button" className="lb-me-action" onClick={onStart}><span><CountUp value={myXp} delay={900} /> XP</span><ArrowRight size={17} aria-hidden="true" /><span className="sr-only">Học tiếp để lên hạng</span></button>
        ) : (
          <button type="button" className="lb-me-action is-login" onClick={onLogin} aria-label="Đăng nhập để có tên trên bảng xếp hạng"><LogIn size={17} aria-hidden="true" /><span className="lb-me-label">Đăng nhập</span></button>
        )}
      </div>
    </div>
  );
}
