import { BookOpen, Check, Languages, Play, Sparkles, Star } from "lucide-react";

export function HeroLearningArt() {
  return <div className="hero-learning-art" aria-hidden="true">
    <div className="hero-art-halo" />
    <div className="hero-art-book-stack">
      <span className="hero-art-book hero-art-book-top"><BookOpen size={30} /></span>
      <span className="hero-art-book hero-art-book-bottom"><BookOpen size={30} /></span>
    </div>
    <div className="hero-art-window">
      <div className="hero-art-window-bar"><i /><i /><i /></div>
      <div className="hero-art-window-body">
        <span className="hero-art-play"><Play size={42} fill="currentColor" strokeWidth={1.5} /></span>
        <span className="hero-art-tasks"><i><Check size={16} strokeWidth={3} /><span /></i><i><Check size={16} strokeWidth={3} /><span /></i></span>
      </div>
      <div className="hero-art-track"><span /><b /></div>
    </div>
    <span className="hero-art-grade">A<sup>+</sup></span>
    <span className="hero-art-language"><Languages size={34} /></span>
    <span className="hero-art-ribbon"><Star size={28} fill="currentColor" /></span>
    <span className="hero-art-spark hero-art-spark-one"><Sparkles size={25} /></span>
    <span className="hero-art-spark hero-art-spark-two">✦</span>
  </div>;
}
