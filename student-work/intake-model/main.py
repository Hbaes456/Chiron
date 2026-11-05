from intake import Intake

# Add a Robot class, a sequence of inputs, and assertions as described in the lesson.
class Robot:
    def __init__(self):
        self.intake = Intake()
testBot = Robot()
testBot.intake.update(1.0, True, False)
assert testBot.intake.output == 1.0
testBot.intake.update(66.0, True, False)
assert testBot.intake.output == 1.0
testBot.intake.update(-66.0, True, False)
assert testBot.intake.output == -1.0
testBot.intake.update(0.5, True, True)
assert testBot.intake.output == 0.0
testBot.intake.update(-0.5, True, True)
assert testBot.intake.output == -0.5
testBot.intake.update(-0.5, False, True)
assert testBot.intake.output == 0.0
testBot.intake.update(-0.5, False, False)
assert testBot.intake.output == 0.0

print("All tests passed!")