




class ColorRobot:

    def __init__(self):
        self.way_point_order="roygbv"
        self.max_distance_order = "rvbgyo"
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
        return distance

    def reorder_to_max_distance(self,waypoints:str):
        count_map:dict[str,int] = dict()
        for waypoint in self.way_point_order:
            count_map[waypoint] = 0
        for waypoint in waypoints:
            count_map[waypoint] += 1
        new_order = ""
        for waypoint in self.max_distance_order:
            for i in range(0,count_map[waypoint]):
                new_order += waypoint
        return new_order



if __name__ == "__main__":
    input = "ggyogrvoogvorryrvgogovvggrggogoogoyvgggyggyyvoorggogovgggoovyrgvgrgvygvggyggogrorrogovvovoyvgoogvogygovygovovrvgyvooyooggvrgvogvroovgoggooygygrogooyvooygygogyyoyoorgvvvggorygoogggogovvyroggoggoggyggogrggyvggvvggoorggogvggorvrgvvoogoyrggyyyyyorrrvvvogygyvrvgovrgygyvgoovorgoyggvoygyrgggggyggogvoyggrgyggvogooorgvyogyoorgygggovgrvyooygoyorogggygyroororroygroyroygoryyogooggyygggyovgggoygyvrovvgrvgovoooorgggyvogvvvorvooggovoyyovyvgovvggovgvooooogorogogooygyovyvorgvoooooyoygvyyggggyogrvoyogogvgyrrvggygggyvgvggyggvggyyorrrgogogogvyyvvogyvoygyvyvvoyrrgvgvgggrgoyyoyygooggorooyrgorvooyrrygoogyroogggrorgggygogyoovgyrgyovgrvgovogryyvgygvgyvoggyrygyrgvooyoygvyrorvyoogrooyvyogogyyoggvgoorovovrgggoggvgyrggoygyggyrrgygvyoyooygrgvvgovgygoogvyrrgoovgvgryoggoggrogoyyrrvggogogoogrorovoooooyoyooooogrvgororyvoggrovrooogyvggrgorgygryvogvgogvooovoovggrggvgyvgyvyogoyovgvgogorvgvyovyryyggyggvgrovrvgvrgroyyrvrgyggygoygyvggrygoygogoggyvroygvgooryrgyyygyroygyovgo"
    robot = ColorRobot()
    distance = robot.calculate_distance(input)
    print(f"Solution part 1 = {distance}")
    new_order = robot.reorder_to_max_distance(input)
    distance = robot.calculate_distance(new_order)
    print(f"Solution part 2 = {distance}")

