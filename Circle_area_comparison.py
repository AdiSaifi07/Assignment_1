import math

def circleAreaCoverage(radiusOfCircle1, radiusOfCircle2):
   if not isinstance(radiusOfCircle1, int) or not isinstance(radiusOfCircle2, int):
       return "Invalid input: both radii must be integers."
   if radiusOfCircle1 <= 0 or radiusOfCircle2 <= 0:
       return "Invalid input: both radii must be positive."

   areaCircle1 = math.pi * (radiusOfCircle1 ** 2)
   areaCircle2 = math.pi * (radiusOfCircle2 ** 2)

   smallerArea = min(areaCircle1, areaCircle2)
   largerArea = max(areaCircle1, areaCircle2)

   coveragePercentage = (smallerArea / largerArea) * 100

   return coveragePercentage

print(circleAreaCoverage(2, 5))
print(circleAreaCoverage(6, 8))