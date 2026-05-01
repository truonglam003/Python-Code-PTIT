# Lớp school để lưu thông tin về đội (team)
class school:
    def __init__(self, team_id, team_name, sch_name):
        self.team_id = team_id        # Mã đội (ví dụ: Team01, Team02, …)
        self.team_name = team_name    # Tên đội
        self.sch_name = sch_name      # Tên trường

# Lớp ThiSinh để lưu thông tin về thí sinh
class ThiSinh:
    def __init__(self, id, name, team):
        self.id = id      # Mã thí sinh (ví dụ: C001, C002, …)
        self.name = name  # Tên thí sinh
        self.team = team  # Đội mà thí sinh thuộc về (gồm team_name + sch_name)

if __name__ == '__main__':
    t = int(input())
    sch = []
    for i in range(t):
        team_id = 'Team{:02d}'.format(i + 1)   # Tạo ID đội theo dạng Team01, Team02, …
        team_name, sch_name = input(), input() # Nhập tên đội và tên trường
        sch.append(school(team_id, team_name, sch_name))  # Lưu vào danh sách sch
    n = int(input())   # Số lượng thí sinh
    ts = []            # Danh sách lưu các đối tượng ThiSinh
    for i in range(n):
        id = 'C{:03d}'.format(i + 1)     # Tạo ID thí sinh (C001, C002, …)
        name, check_team, team = input(), input(), ''   # Nhập tên, mã đội mà thí sinh đăng ký, và chuỗi team rỗng
        for j in range(len(sch)):
            if check_team == sch[j].team_id:  # Nếu mã đội nhập khớp với team_id
                team += sch[j].team_name + " " + sch[j].sch_name  # Gán team_name + sch_name
        ts.append(ThiSinh(id, name, team))  # Thêm đối tượng thí sinh vào danh sách
    ts.sort(key = lambda x : x.name) # Sắp xếp thí sinh theo tên (alphabet)
    for x in ts: print(x.id, x.name, x.team)