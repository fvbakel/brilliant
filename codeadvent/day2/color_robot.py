




class ColorRobot:

    def __init__(self):
        self.way_point_order="roygbv"
        self.distance_map:dict[str,int] = dict()
        self._make_distance_map()

    def _make_distance_map(self):
        for index_start,start in enumerate(self.way_point_order):
            for index_next,next in enumerate(self.way_point_order):
                key = f"{start}{next}"
                distance = index_next - index_start
                if distance <= 0:
                    distance = distance + len(self.way_point_order)
                self.distance_map[key] = distance


    def calculate_distance(self,instructions:str,start_pos:str="r"):
        start = start_pos
        distance = 0
        for next in instructions:
            key = f"{start}{next}"
            distance += self.distance_map[key]
            start = next
            print(f"Found step {key} distance = {self.distance_map[key]}")
        return distance

if __name__ == "__main__":
    input = "ggyogrvoogvorryrvgogovvggrggogoogoyvgggyggyyvoorggogovgggoovyrgvgrgvygvggyggogrorrogovvovoyvgoogvogygovygovovrvgyvooyooggvrgvogvroovgoggooygygrogooyvooygygogyyoyoorgvvvggorygoogggogovvyroggoggoggyggogrggyvggvvggoorggogvggorvrgvvoogoyrggyyyyyorrrvvvogygyvrvgovrgygyvgoovorgoyggvoygyrgggggyggogvoyggrgyggvogooorgvyogyoorgygggovgrvyooygoyorogggygyroororroygroyroygoryyogooggyygggyovgggoygyvrovvgrvgovoooorgggyvogvvvorvooggovoyyovyvgovvggovgvooooogorogogooygyovyvorgvoooooyoygvyyggggyogrvoyogogvgyrrvggygggyvgvggyggvggyyorrrgogogogvyyvvogyvoygyvyvvoyrrgvgvgggrgoyyoyygooggorooyrgorvooyrrygoogyroogggrorgggygogyoovgyrgyovgrvgovogryyvgygvgyvoggyrygyrgvooyoygvyrorvyoogrooyvyogogyyoggvgoorovovrgggoggvgyrggoygyggyrrgygvyoyooygrgvvgovgygoogvyrrgoovgvgryoggoggrogoyyrrvggogogoogrorovoooooyoyooooogrvgororyvoggrovrooogyvggrgorgygryvogvgogvooovoovggrggvgyvgyvyogoyovgvgogorvgvyovyryyggyggvgrovrvgvrgroyyrvrgyggygoygyvggrygoygogoggyvroygvgooryrgyyygyroygyovgo"
    robot = ColorRobot()
    distance = robot.calculate_distance(input)
    print(distance)

