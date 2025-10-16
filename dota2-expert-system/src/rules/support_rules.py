from experta import *
from knowledge_base.heroes import HEROES, HERO_TAGS

class SupportRules:
    # Правила высокого приоритета
    @Rule(Fact(playstyle='defensive'), salience=20)
    def defensive_pref(self):
        # Защитный стиль — приоритет лекарей и аур
        for h, tags in HERO_TAGS.items():
            if 'healer' in tags:
                self.adjust_score(h, 3, "playstyle:defensive healer")
            if 'aura' in tags:
                self.adjust_score(h, 2, "playstyle:defensive aura")
            if 'sustain' in tags:
                self.adjust_score(h, 1, "playstyle:defensive sustain")

    @Rule(Fact(playstyle='aggressive'), salience=20)
    def aggressive_pref(self):
        # Агрессивный саппорт — нукеры, дизейблеры, роумеры
        for h, tags in HERO_TAGS.items():
            if 'nuker' in tags:
                self.adjust_score(h, 3, "playstyle:aggressive nuker")
            if 'disabler' in tags or 'stun' in tags:
                self.adjust_score(h, 2, "playstyle:aggressive disabler")
            if 'roamer' in tags:
                self.adjust_score(h, 2, "playstyle:aggressive roamer")

    @Rule(Fact(need_roam=True), salience=25)
    def need_roam_rule(self):
        for h, tags in HERO_TAGS.items():
            if 'roamer' in tags:
                self.adjust_score(h, 3, "need_roam")
            if 'global' in tags:
                self.adjust_score(h, 1, "need_roam global")

    @Rule(Fact(need_push=True), salience=25)
    def need_push_rule(self):
        for h, tags in HERO_TAGS.items():
            if 'push' in tags or 'aoe' in tags:
                self.adjust_score(h, 3, "need_push")
            if 'siege' in tags:
                self.adjust_score(h, 2, "need_push siege")

    @Rule(Fact(need_save=True), salience=30)
    def need_save_rule(self):
        for h, tags in HERO_TAGS.items():
            if 'save' in tags or 'strong_save' in tags:
                self.adjust_score(h, 4, "need_save")

    # Правила по врагам — анализ списка вражеских героев
    @Rule(Fact(enemy_heroes=MATCH.enemies), salience=15)
    def analyse_enemies(self, enemies):
        # если вражеские герои имеют определённые теги — адаптируем
        # подсчёт тегов среди врагов
        tag_counts = {}
        for e in enemies:
            t = HERO_TAGS.get(e, [])
            for tt in t:
                tag_counts[tt] = tag_counts.get(tt, 0) + 1

        # Если много героев с сильными сэйвами/стойкостью — берём дизейблов и поглощателей урона
        if tag_counts.get('save', 0) >= 1 or tag_counts.get('tank', 0) >= 1:
            for h, tags in HERO_TAGS.items():
                if 'silence' in tags or 'hex' in tags or 'disabler' in tags:
                    self.adjust_score(h, 2, "counter enemy save/tank")
                if 'pure_damage' in tags or 'high_burst' in tags:
                    self.adjust_score(h, 1, "counter enemy tank")

        # Против сильных хилингов — берём шард/сильные стан/атаки по хилу
        if tag_counts.get('healer', 0) >= 1:
            for h, tags in HERO_TAGS.items():
                if 'silence' in tags or 'dot' in tags:
                    self.adjust_score(h, 2, "counter enemy healer")

        # Против heavy magic lineup — берём save /euls /pipe counters (а именно: герои, которые могут контролировать)
        if tag_counts.get('magic_damage', 0) >= 2:
            for h, tags in HERO_TAGS.items():
                if 'save' in tags or 'dispell' in tags:
                    self.adjust_score(h, 2, "counter enemy magic")

    # Правила по союзникам — если у союзников нет контроля, добавляем дисейблов
    @Rule(Fact(allied_cores=MATCH.allies), salience=12)
    def analyse_allies(self, allies):
        allied_tags = {}
        for a in allies:
            t = HERO_TAGS.get(a, [])
            for tt in t:
                allied_tags[tt] = allied_tags.get(tt, 0) + 1

        # если в команде мало дизейблов — повышаем дисейблы
        if allied_tags.get('disabler', 0) == 0:
            for h, tags in HERO_TAGS.items():
                if 'disabler' in tags or 'stun' in tags:
                    self.adjust_score(h, 3, "ally lacks disabler")

        # если нет пуша — добавить саппортов с пуш потенциалом
        if allied_tags.get('push', 0) == 0:
            for h, tags in HERO_TAGS.items():
                if 'push' in tags:
                    self.adjust_score(h, 2, "ally lacks push")

    # Обобщающие правила поддержки — предпочтения по ролям и комбинациям
    @Rule(Fact(role='hard_support'), salience=5)
    def baseline_support_preferences(self):
        # небольшие базовые очки для типичных саппортов
        for h, tags in HERO_TAGS.items():
            if 'support' in tags:
                self.adjust_score(h, 1, "baseline support")

            if 'lane_support' in tags:
                self.adjust_score(h, 1, "baseline lane support")

    # Фоллоу-ап: после всех правил можно скорректировать подбор
    @Rule(Fact(role='hard_support'), salience=0)
    def finalize_scoring(self):
        # пример: если у героя низкое очко по другим параметрам, но у него strong_save и allies имеют high burst — bump
        # (можно добавить дополнительные эвристики)
        # Это правило служит тупо для демонстрации, здесь можно расширять
        for h, tags in HERO_TAGS.items():
            if 'strong_save' in tags:
                # см. союзников/врагов — если нет, оставим
                self.adjust_score(h, 0, "finalize: strong_save considered")