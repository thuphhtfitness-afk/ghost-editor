S=[("Nữ 27–34","Vào phòng gym biết làm gì",["Giơ tay sát tường (chạm / chưa chạm)","Giữ plank (giây)","Ngồi xổm xuống ghế đúng (số lần)"],["Đo 3 số mốc","Mỗi ngày 1 lần giãn cổ vai 2 phút","Bữa nào cũng có đạm","Tự tập 4 động tác nền 2 buổi"]),
("Nữ 35–44","Có một lịch giữ được",["Số tầng leo trước khi phải nghỉ","Đau lưng cuối ngày (0–10)","Mệt lúc 7 giờ tối (0–10)"],["Đo 3 số mốc","Tập cúi, bế đúng mỗi khi nhấc đồ","Chuẩn bị 3 bữa nhanh có đạm","Bài 15 phút, 3 lần trong tuần"]),
("Nữ 45–55","Tự tin hơn với việc hằng ngày",["Đứng lên ngồi xuống 5 lần (giây)","Đứng một chân, có chỗ vịn (giây)","Số giờ ngủ trung bình"],["Đo 3 số mốc","Leo bậc và đứng dậy có kiểm soát","Mỗi ngày 1 món giàu đạm, 1 món giàu canxi","Bài thăng bằng 5 phút, 3 lần trong tuần"]),
("Nam 30–39","2 buổi mỗi tuần thành nếp",["Vòng bụng (cm)","Chống đẩy đúng (số cái)","Bước bục 3 phút: mức mệt (0–10)"],["Đo 3 số mốc","Khởi động 5 phút trước khi chơi thể thao","Đổi 1 thói quen ăn sau tiếp khách","2 buổi toàn thân"]),
("Nam 40–50","Hiểu cơ thể mình và bước tiếp theo",["Vòng bụng (cm)","Đứng lên ngồi xuống 5 lần (giây)","Treo xà hoặc cầm tạ đi bộ (giây)"],["Đo 3 số mốc, khám sức khoẻ nếu lâu chưa khám","Tập gập hông và đứng dậy đúng","Bớt 1 bữa rượu bia, ngủ đủ 5/7 đêm","2 buổi toàn thân"])]
h='''<!doctype html><meta charset="utf-8"><style>
@page{size:A4;margin:12mm}body{font-family:'DejaVu Sans',sans-serif;font-size:11px;color:#111;margin:0}
section{page-break-after:always}section:last-child{page-break-after:auto}
h1{font-size:19px;margin:0}h2{font-size:12.5px;margin:12px 0 4px}table{width:100%;border-collapse:collapse}
td,th{border:1px solid #777;padding:5px;text-align:left}th{background:#eee}.d td{height:25px;text-align:left;vertical-align:top;width:14.2%}
.w{border-bottom:1px solid #999;height:20px}.n{font-size:9.5px;color:#333;margin-top:8px}</style>'''
for name,goal,m,w in S:
    h+=f'<section><h1>HPF · Phiếu 30 ngày · {name}</h1><p>Mục tiêu: <b>{goal}</b> (mục tiêu, không phải cam kết kết quả)<br>Ngày bắt đầu: ............ &nbsp; Điều tôi muốn đỡ nhất: ....................................</p>'
    h+='<h2>1. Ba số đo của tôi</h2><table><tr><th style="width:46%">Số đo</th><th>Ngày 1</th><th>Ngày 15</th><th>Ngày 30</th></tr>'+''.join(f'<tr><td>{x}</td><td></td><td></td><td></td></tr>' for x in m)+'</table>'
    h+='<h2>2. Việc mỗi tuần</h2><table>'+''.join(f'<tr><td style="width:12%">Tuần {i+1}</td><td>{x}</td><td style="width:14%">Đã làm ☐</td></tr>' for i,x in enumerate(w))+'</table>'
    h+='<h2>3. Đánh dấu mỗi ngày: T = có tập · số = giờ ngủ · ! = đau, mệt bất thường</h2><table class="d">'
    for r in range(5):
        h+='<tr>'+''.join(f'<td>{r*7+c+1 if r*7+c+1<=30 else ""}</td>' for c in range(7))+'</tr>'
    h+='</table><h2>4. Ngày 30, tôi tự hỏi</h2><table><tr><th>Câu hỏi</th><th style="width:14%">Có</th></tr>'
    h+=''.join(f'<tr><td>{q}</td><td>☐</td></tr>' for q in ["Số đo đứng yên dù đã tập đều?","Có động tác làm tôi đau, hoặc không biết mình làm đúng chưa?","Tôi bỏ giữa chừng quá 1 tuần?","Hai bên cơ thể lệch nhau rõ?","Tôi muốn tập tiếp nhưng không biết tăng thế nào?"])+'</table>'
    h+='<p>Có từ một ô "Có": nên để HLV xem trực tiếp. Comment 3 số đo hoặc đặt lịch khám body HPF.</p><p>Điều tôi thấy khác sau 30 ngày:</p><div class="w"></div><div class="w"></div>'
    h+='<p class="n">Dừng tập và đi khám nếu đau ngực, chóng mặt, khó thở lúc nghỉ, tê lan tay chân, hoặc đau tăng khi tập. Người có bệnh tim, huyết áp, đang mang thai, mới sinh hoặc đang điều trị: hỏi bác sĩ trước. Bài thăng bằng làm cạnh chỗ vịn. Phiếu này không thay thế khám bệnh.</p></section>'
open('HPF_Phieu_30_ngay.html','w').write(h)
