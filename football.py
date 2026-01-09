class FootballPlayer:
    def __init__(self, name, age, team, position):
        self.name = name
        self.age = age
        self.team = team
        self.position = position

    def display_info(self):
        print(self.name, self.age, self.team, self.position)

    def play(self):
        print(f"{self.name} is playing for {self.team} as {self.position}")


class Striker(FootballPlayer):
    def __init__(self, name, age, team, goals_scored):
        super().__init__(name, age, team, "Striker")
        self.goals_scored = goals_scored

    def score_goal(self):
        self.goals_scored += 1
        print(f"Goal scored! Total goals: {self.goals_scored}")

    def play(self):
        print("Trying to score goals")


class Midfielder(FootballPlayer):
    def __init__(self, name, age, team, assists):
        super().__init__(name, age, team, "Midfielder")
        self.assists = assists

    def make_assist(self):
        self.assists += 1
        print(f"Assist made! Total assists: {self.assists}")

    def play(self):
        print("Controlling the midfield")


class Defender(FootballPlayer):
    def __init__(self, name, age, team, tackles_made):
        super().__init__(name, age, team, "Defender")
        self.tackles_made = tackles_made

    def make_tackle(self):
        self.tackles_made += 1
        print(f"Tackle made! Total tackles: {self.tackles_made}")

    def play(self):
        print("Defending the goal")


class Goalkeeper(FootballPlayer):
    def __init__(self, name, age, team, saves_made):
        super().__init__(name, age, team, "Goalkeeper")
        self.saves_made = saves_made

    def make_save(self):
        self.saves_made += 1
        print(f"Save made! Total saves: {self.saves_made}")

    def play(self):
        print("Guarding the goal")
