import pygame
import sys

pygame.init()

# Ekran boyutu
genislik, yukseklik = 600, 400
ekran = pygame.display.set_mode((genislik, yukseklik))
pygame.display.set_caption("🐍 Yılan Oyunu")

# Renkler (RGB formatında)
siyah = (0, 0, 0)
yesil = (0, 255, 0)
kirmizi = (255, 0, 0)

# FPS (oyun hızı)
saat = pygame.time.Clock()
import random

yilan_konum = [100, 50]  # Başlangıç pozisyonu
yilan_govde = [[100, 50], [90, 50], [80, 50]]

elma_konum = [random.randrange(1, (genislik//10)) * 10,
               random.randrange(1, (yukseklik//10)) * 10]
elma_cikti = True

yön = 'SAĞ'
degisim = yön

skor = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and yön != 'AŞAĞI':
                degisim = 'YUKARI'
            elif event.key == pygame.K_DOWN and yön != 'YUKARI':
                degisim = 'AŞAĞI'
            elif event.key == pygame.K_LEFT and yön != 'SAĞ':
                degisim = 'SOL'
            elif event.key == pygame.K_RIGHT and yön != 'SOL':
                degisim = 'SAĞ'

    yön = degisim

    # Yönlere göre hareket
    if yön == 'YUKARI':
        yilan_konum[1] -= 10
    if yön == 'AŞAĞI':
        yilan_konum[1] += 10
    if yön == 'SOL':
        yilan_konum[0] -= 10
    if yön == 'SAĞ':
        yilan_konum[0] += 10

    # Gövde güncelle
    yilan_govde.insert(0, list(yilan_konum))
    if yilan_konum[0] == elma_konum[0] and yilan_konum[1] == elma_konum[1]:
        skor += 1
        elma_cikti = False
    else:
        yilan_govde.pop()

    if not elma_cikti:
        elma_konum = [random.randrange(1, (genislik//10)) * 10,
                       random.randrange(1, (yukseklik//10)) * 10]
    elma_cikti = True

    # Arka plan
    ekran.fill(siyah)

    # Yılanı çiz
    for parca in yilan_govde:
        pygame.draw.rect(ekran, yesil, pygame.Rect(parca[0], parca[1], 10, 10))

    # Elmayı çiz
    pygame.draw.rect(ekran, kirmizi, pygame.Rect(elma_konum[0], elma_konum[1], 10, 10))

    # Sınır kontrolü (oyun bitiş)
    if yilan_konum[0] < 0 or yilan_konum[0] > genislik-10:
        break
    if yilan_konum[1] < 0 or yilan_konum[1] > yukseklik-10:
        break

    # Kendine çarpma
    for blok in yilan_govde[1:]:
        if yilan_konum[0] == blok[0] and yilan_konum[1] == blok[1]:
            pygame.quit()
            sys.exit()

    pygame.display.update()
    saat.tick(15)
   
    def skoru_goster(skor):
        font = pygame.font.SysFont('Arial', 25)
        skor_yazi = font.render(f"Skor: {skor}", True, (255, 255, 255))
        ekran.blit(skor_yazi, [10, 10])

    skoru_goster(skor) 
