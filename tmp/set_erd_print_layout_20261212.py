from pathlib import Path
import json,hashlib
r=Path('E:/BCDATN')
o=r/'output/database-design-report-20261212'
state=json.loads((o/'state.json').read_text(encoding='utf-8'))
build=Path(state['build'])
name='Components/main/chuong_4_database_design.tex'
p=r/name
text=p.read_text(encoding='utf-8')
start=text.index(r'\clearpage'+'\n'+r'\begin{landscape}')
end=text.index(r'\clearpage',text.index(r'\end{landscape}',start))+len(r'\clearpage')
new=r'''\clearpage
% Trang A4 ngang, xoay toàn bộ trang khi hiển thị để phù hợp bản in đóng cuốn.
\begingroup
\newgeometry{layoutwidth=297mm,layoutheight=210mm,left=2.5cm,right=2cm,top=2.5cm,bottom=2.5cm}
\setlength{\paperwidth}{297mm}
\setlength{\paperheight}{210mm}
\setlength{\headwidth}{\textwidth}
\special{papersize=297mm,210mm}
\makeatletter\PLS@Rotate{270}\makeatother
\begin{figure}[p]
    \centering
    \includegraphics[width=\linewidth,height=.87\textheight,keepaspectratio]{Images/diagram/ERD_HT.png}
    \caption{Mô hình thực thể--liên kết tổng thể của UNIASSET}
    \label{fig:ch4-erd-chen}
    \par\smallskip
    {\footnotesize
    Sơ đồ độ phân giải cao:
    \href{https://drive.google.com/file/d/1EYMwHiJX64vIpvHhDxKvVNqpYD4T_Qev/view}{Xem trên Google Drive}.
    \par}
\end{figure}
\clearpage
\makeatletter\PLS@Rotate{0}\makeatother
\endgroup
\restoregeometry
\special{papersize=210mm,297mm}'''
text=text[:start]+new+text[end:]
p.write_text(text,encoding='utf-8')
(build/name).write_text(text,encoding='utf-8')
(o/'database-design-prepared.tex').write_text(text,encoding='utf-8')
manifest=json.loads((build/'source-hashes.json').read_text(encoding='utf-8'))
manifest[str(Path(name))]=hashlib.sha256(p.read_bytes()).hexdigest()
(build/'source-hashes.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
state['erdLayout']='A4 landscape media, rotated 270 degrees for portrait viewing; entire page matches supplied sample'
(o/'state.json').write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8')
print('Updated ERD page and source snapshot.')

