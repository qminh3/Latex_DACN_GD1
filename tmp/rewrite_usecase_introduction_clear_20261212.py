from pathlib import Path
import re,json,difflib,hashlib,shutil
R=Path(r'E:\BCDATN')
O=R/'output/chapter4-architecture-clear-20261212'
n='Components/main/chuong_4_usecases.tex'
old=(R/n).read_text(encoding='utf-8-sig')
end=old.index(r'\subsection{Sơ đồ use case tổng quan}')
intro=r'''\section{Sơ đồ use case của hệ thống}
\label{sec:ch4-usecases}

\subsection{Mục đích của sơ đồ}
Sơ đồ use case thể hiện ai sử dụng hệ thống và những chức năng họ thực hiện. Trong UNIASSET, các tác nhân chính gồm nhân viên đơn vị, cán bộ QLTS, người thẩm định Tài chính, Ban Giám hiệu, quản trị viên và người dùng nhà cung cấp. Quyền thao tác được xác định theo trách nhiệm và phạm vi công việc của từng người.

Sơ đồ tổng quan trình bày các nhóm chức năng và mối liên hệ với người sử dụng. Các sơ đồ chi tiết làm rõ từng nhóm như quản lý nhà cung cấp, ngân sách và kế hoạch mua sắm, đấu thầu, hợp đồng, kho và tài sản, kiểm kê, quản trị và thông báo.

Trong sơ đồ, đường nối cho biết tác nhân tham gia chức năng nào. Quan hệ \textit{include} thể hiện hành vi được thực hiện như một phần bắt buộc của use case; quan hệ \textit{extend} thể hiện hành vi bổ sung khi có điều kiện phù hợp \cite{omg-uml-251}. Trình tự các bước công việc được mô tả riêng trong phần quy trình nghiệp vụ.

Đặc tả chi tiết từng use case được trình bày tại Phụ lục~\ref{app:usecase-specifications}, gồm người thực hiện, điều kiện, các bước xử lý, kết quả và tình huống ngoại lệ. Bảng~\ref{tab:c3-scenario-summary} ở Chương 3 tóm tắt các kịch bản chính để liên kết những chức năng này với công việc thực tế.

'''
new=intro+old[end:]
assert new.count(r'\label{sec:ch4-usecases}')==1
assert new[end:]!=old[end:]  # Intro length changes; compare by preserved tail below.
assert new.endswith(old[end:])
assert r'\path{Images/usecase}' not in intro
assert all(q not in intro for q in ['hình mới','bộ trước','mã cũ','được lấy từ thư mục'])
(R/n).write_bytes(new.replace('\r\n','\n').replace('\n','\r\n').encode('utf-8'))
(O/'chuong_4_usecases.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=n+' (before)',tofile=n+' (after)')),encoding='utf-8')
# Update the separate build using only the two authorized source edits.
build=R/'tmp/architecture-clear-build-20261212'
hashes=json.loads((build/'source-hashes.json').read_text(encoding='utf-8'))
authorized={'Components/main/chuong_4.tex','Components/main/chuong_4_usecases.tex'}
for rel,h in hashes.items():
    normalized=rel.replace('\\','/')
    if normalized not in authorized:
        assert hashlib.sha256((R/rel).read_bytes()).hexdigest()==h,'Unrelated source changed: '+rel
for rel in authorized:
    shutil.copy2(R/rel,build/rel)
    key=next(k for k in hashes if k.replace('\\','/')==rel)
    hashes[key]=hashlib.sha256((R/rel).read_bytes()).hexdigest()
(build/'source-hashes.json').write_text(json.dumps(hashes,ensure_ascii=False,indent=2),encoding='utf-8')
print('Renamed use case section and replaced its introduction; removed directory paths and revision history.')
