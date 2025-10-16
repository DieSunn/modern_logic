from experta import *
from knowledge_base.heroes import HEROES, HERO_TAGS, ALL_HEROES
from rules.support_rules import SupportRules

class Dota2ExpertSystem(SupportRules, KnowledgeEngine):
    @DefFacts()
    def _initial_action(self):
        yield Fact(action='select_hero')

    @Rule(Fact(action='select_hero'))
    def set_role(self):
        self.declare(Fact(role='hard_support'))

    def reset(self):
        super().reset()
        self.scores = {h: 0 for h in HEROES.keys()}
        self.reasons = {h: [] for h in HEROES.keys()}

    def adjust_score(self, hero, points, reason=None):
        if hero not in self.scores:
            return
        self.scores[hero] += points
        if reason:
            self.reasons[hero].append((points, reason))

    def recommend_heroes(self, top_n=7):
        ranked = sorted(self.scores.items(), key=lambda kv: (-kv[1], kv[0]))
        lines = []
        lines.append("Top recommendations (hero — score):")
        for hero, score in ranked[:top_n]:
            tags = ', '.join(HERO_TAGS.get(hero, []))
            lines.append(f"- {hero} — {score} (tags: {tags})")
            if self.reasons[hero]:
                reasons = '; '.join([f"{p:+} {r}" for p, r in self.reasons[hero]])
                lines.append(f"    reasons: {reasons}")
        return "\n".join(lines)