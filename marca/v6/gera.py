"""Marca v6 (logo mandada pelo dono em 30/12/2026 20:39). oficial.png -> medalhao.png (cartao final), uma_cor.png (selo no alto dos videos e capas), perfil.jpg."""
import cv2, numpy as np
B = cv2.imread('oficial.png').astype(np.float32); H, W = B.shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
cre = np.median(B[5:60, 5:60].reshape(-1, 3), 0); D = np.linalg.norm(B - cre, axis=2)
ys, xs = np.where(D > 60); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2; print('aro', cx, cy, rx, ry)
E = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
# medalhao: recorte exato no aro dourado, fundo transparente
m = (D > 60).astype(np.uint8); ct = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)
# o aro foi desenhado a mao: segue o contorno dourado de verdade (raio por angulo, suavizado), 4 px para dentro
f_ = ct[:, 0, :].astype(np.float32); an = np.arctan2(f_[:, 1] - cy, f_[:, 0] - cx); r_ = np.hypot(f_[:, 0] - cx, f_[:, 1] - cy); b_ = np.floor((an + np.pi) / (2 * np.pi) * 720).astype(int) % 720
R = np.array([np.median(r_[b_ == i]) if (b_ == i).any() else np.nan for i in range(720)]); R = np.interp(np.arange(720), np.flatnonzero(~np.isnan(R)), R[~np.isnan(R)]); g_ = np.exp(-.5 * (np.arange(-24, 25) / 7) ** 2); R = np.convolve(np.r_[R[-24:], R, R[:24]], g_ / g_.sum(), 'valid') - 4
t_ = (np.arange(720) + .5) / 720 * 2 * np.pi - np.pi; z = np.zeros((H * 4, W * 4), np.uint8); cv2.fillPoly(z, [np.int32(np.c_[(cx + R * np.cos(t_)) * 4 + 2, (cy + R * np.sin(t_)) * 4 + 2])], 255)
a = cv2.resize(z, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; M = np.dstack([B, a * 255])
T = np.float32([[1230 / (2 * rx), 0, 627 - cx * 1230 / (2 * rx)], [0, 1230 / (2 * ry), 627 - cy * 1230 / (2 * ry)]])
P = M.astype(np.float32); P[..., :3] *= a[..., None]; P = cv2.warpAffine(P, T, (1254, 1254), flags=cv2.INTER_LINEAR); k = np.maximum(P[..., 3:], 1e-3) / 255; P[..., :3] = np.clip(P[..., :3] / k, 0, 255); cv2.imwrite('medalhao.png', P.astype(np.uint8))
# selo de uma cor: tudo o que e tinta, sem o aro; a borda dourada das folhas fica mais leve para o livro nao virar um bloco
A = np.clip((D - 28) / 55, 0, 1); A[E > .935] = 0
hsv = cv2.cvtColor(B.astype(np.uint8), cv2.COLOR_BGR2HSV); ouro = (hsv[..., 0] >= 12) & (hsv[..., 0] <= 35) & (hsv[..., 1] > 60)
fo = np.zeros((H, W), np.uint8)
for q in ([(345, 350), (190, 572), (560, 545), (627, 545), (620, 535), (500, 495), (245, 522)], [(905, 350), (1062, 572), (690, 550), (627, 560), (625, 545), (750, 495), (1005, 522)]): cv2.fillPoly(fo, [np.array(q, np.int32)], 1)
ouro = cv2.morphologyEx(ouro.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); ouro = cv2.morphologyEx(ouro, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); pag = cv2.GaussianBlur(((fo > 0) & (ouro > 0)).astype(np.float32), (0, 0), 1.2)
A = A * (1 - pag) + .42 * pag
so = np.zeros((H, W), np.uint8); so[200:372, 455:800] = 1; f = cv2.morphologyEx((A > .5).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); sol = np.sqrt((xx - 626) ** 2 + (yy - 366) ** 2) < 158   # sol cheio, sem o grao do ouro
A = np.where((so > 0) & sol & (hsv[..., 1] > 60) & (hsv[..., 0] < 40), 1, A); q = cv2.morphologyEx((A > .5).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); A[(so > 0) & sol & (yy < 325) & (q > 0)] = 1
ys, xs = np.where(A > .2); c = A[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; S = max(c.shape); p = np.zeros((S, S), np.float32); p[(S - c.shape[0]) // 2:][:c.shape[0], (S - c.shape[1]) // 2:][:, :c.shape[1]] = c
p = cv2.copyMakeBorder(cv2.resize(p, (1230, 1230), interpolation=cv2.INTER_CUBIC), 12, 12, 12, 12, cv2.BORDER_CONSTANT)
o = np.zeros((1254, 1254, 4), np.uint8); o[..., :3] = (12, 12, 28); o[..., 3] = np.clip(p * 255, 0, 255); cv2.imwrite('uma_cor.png', o)
cv2.imwrite('perfil.jpg', cv2.resize(B, (1080, 1080), interpolation=cv2.INTER_AREA).astype(np.uint8), [1, 95])
