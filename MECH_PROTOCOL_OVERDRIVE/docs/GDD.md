# GAME DESIGN DOCUMENT (GDD)
# MECH PROTOCOL: OVERDRIVE

**Mata Kuliah:** Perancangan Program Game (Semester 1 / Pertemuan Awal)  
**Platform Target:** PC (Windows / Linux / macOS)  
**Teknologi:** Python 3.11+ & `pygame-ce` (*Pygame Community Edition*)  
**Arsitektur:** Strict Object-Oriented Programming (OOP), Vector Math 2D, State Machine Pattern  

---

## DAFTAR ISI
1. [Ringkasan Eksekutif & Konsep Dasar](#1-ringkasan-eksekutif--konsep-dasar)
2. [Analisis MDA Framework (Mechanics, Dynamics, Aesthetics)](#2-analisis-mda-framework)
3. [Core Game Loop & State Flowchart](#3-core-game-loop--state-flowchart)
4. [Arsitektur Perangkat Lunak & Penerapan 4 Pilar OOP](#4-arsitektur-perangkat-lunak--penerapan-4-pilar-oop)
5. [Matematika & Fisika Game 2D](#5-matematika--fisika-game-2d)
6. [Sistem Modular Senjata & Hardpoints](#6-sistem-modular-senjata--hardpoints)
7. [Desain AI Musuh & Perilaku Kawanan (Boids Steering)](#7-desain-ai-musuh--perilaku-kawanan-boids-steering)
8. [Sistem Ekonomi, Toko Inter-Wave, & Balancing](#8-sistem-ekonomi-toko-inter-wave--balancing)
9. [Panduan Tanya-Jawab Ujian Akademik (UTS / UAS)](#9-panduan-tanya-jawab-ujian-akademik-uts--uas)

---

## 1. RINGKASAN EKSEKUTIF & KONSEP DASAR

### 1.1 High Concept & Elevator Pitch
*Mech Protocol: Overdrive* adalah game **2D Top-Down Sci-Fi Arena Shooter / Wave Survival Rogue-lite** di mana pemain mengendalikan sebuah unit robot tempur (*Mech*) modular berkekuatan tinggi di arena planet terisolasi. Pemain harus bertahan hidup dari gempuran kawanan drone alien yang bermutasi selama 60 detik per gelombang, mengumpulkan nanite scrap, dan memodifikasi hardpoint senjata serta modul lambung di antara gelombang pertempuran hingga menghadapi kapal induk *Boss Dreadnought*.

### 1.2 Inspirasi Desain
Game ini mengombinasikan ketegangan posisi manuver dari *Brotato* dengan kepuasan memusnahkan kerumunan masif (*power fantasy*) dari *Vampire Survivors*, diperkaya dengan tema visual **Cyberpunk Neon Sci-Fi** dan sintesis audio prosedural tanpa ketergantungan aset eksternal (*zero external dependency*).

---

## 2. ANALISIS MDA FRAMEWORK

MDA (*Mechanics, Dynamics, Aesthetics*) adalah kerangka kerja formal untuk menganalisis dan merancang game secara terstruktur:

```mermaid
graph LR
    Mechanics["MECHANICS\n(Aturan, Kode & Aksi)"] --> Dynamics["DYNAMICS\n(Sistem & Pola Bermain)"]
    Dynamics --> Aesthetics["AESTHETICS\n(Emosi & Pengalaman Pemain)"]
```

### 2.1 Mechanics (Aturan, Variabel, dan Input)
- **Pergerakan 8-Arah (WASD/Panah):** Menggunakan akselerasi vektor, kecepatan maksimal, dan friksi redaman.
- **Bidikan Bebas 360° (Mouse Tracking):** Turret mech memutar moncong laras mengikuti koordinat kursor mouse secara presisi.
- **Overdrive Boost / Dash (SPACE):** Dorongan thruster berkecepatan tinggi dengan *invulnerability frames* (i-frames) dan cooldown 1.4 detik.
- **Modular Hardpoint Slots:** Mech memiliki 6 titik pasang senjata yang dapat dipasangi berbagai jenis senjata secara independen.
- **Pertahanan Berlapis:** Perisai (*Energy Shield*) menyerap kerusakan terlebih dahulu sebelum mengurangi integritas lambung (*Hull HP*), serta beregenerasi otomatis setelah beberapa detik tidak terkena serangan.
- **Sistem Drop & Tarikan Magnetik:** Musuh menjatuhkan kristal Scrap yang tertarik menuju pemain ketika berada di dalam *Pickup Radius*.
- **Wave Timer 60 Detik:** Setiap gelombang dibatasi waktu 60 detik. Saat timer habis, seluruh sisa musuh biasa dibersihkan dan pemain memasuki toko (*Inter-Wave Shop*).

### 2.2 Dynamics (Interaksi Sistem & Perilaku Pemain)
- **Keseimbangan Kiting vs Memungut Scrap:** Pemain harus menjaga jarak aman (*kiting*) dari musuh berbahaya, namun terdorong untuk bermanuver mendekati area berbahaya demi memungut kristal scrap sebelum gelombang berakhir.
- **Penentuan Prioritas Sasaran:** Pemain harus memutuskan apakah membidik musuh cepat bertubuh rapuh (*SwarmDrone*), musuh penyerbu berkecepatan tinggi (*RusherBug*), atau penembak jarak jauh (*ShooterTurret*).
- **Pengambilan Keputusan Investasi Ekonomi:** Pada layar toko antar-gelombang, pemain menghadapi dilema: membeli senjata baru untuk hardpoint kosong, meningkatkan level senjata utama, atau memperkuat pertahanan pasif (*Armor/HP/Speed*).

### 2.3 Aesthetics (Pengalaman Emosional Pemain)
- **Tense (Menegangkan):** Sensasi panik dan fokus penuh saat layar dipadati puluhan musuh dan indikator sisa waktu menunjukkan 10 detik terakhir.
- **Satisfying (Memuaskan):** Kepuasan visual dan audio saat tembakan senjata berat (seperti roket AOE atau laser penembus) meledakkan sekelompok musuh sekaligus disertai angka damage melayang dan getaran layar (*screen shake*).
- **Engaging & Strategic (Adiktif):** Dorongan untuk terus mencoba kombinasi senjata baru (*build variety*) guna mengalahkan Boss Dreadnought di gelombang puncak.

---

## 3. CORE GAME LOOP & STATE FLOWCHART

### 3.1 Siklus Utama Permainan
$$\text{Arena Wave (60 Detik)} \longrightarrow \text{Kumpulkan Scrap} \longrightarrow \text{Inter-Wave Shop (Beli/Upgrade)} \longrightarrow \text{Next Wave (Skalasi Musuh)}$$

### 3.2 Diagram Alur State Machine Permainan
Game dikendalikan oleh mesin status (*State Machine Pattern*) yang mengisolasi logika dan antarmuka tiap fase permainan:

```mermaid
stateDiagram-v2
    [*] --> MENU
    MENU --> PLAYING : Tekan START / SPACE / ENTER
    PLAYING --> PAUSE : Tekan ESC
    PAUSE --> PLAYING : Tekan ESC / Klik Layar
    PLAYING --> SHOP : Timer 60s Habis (Wave Cleared)
    SHOP --> PLAYING : Tekan NEXT WAVE
    PLAYING --> GAME_OVER : HP Pemain <= 0
    PLAYING --> VICTORY : Boss Wave Tereliminasi
    GAME_OVER --> PLAYING : Reboot Mech
    VICTORY --> MENU : Main Menu
```

---

## 4. ARSITEKTUR PERANGKAT LUNAK & PENERAPAN 4 PILAR OOP

Game ini dirancang secara modular dengan pemisahan tanggung jawab yang ketat (*Single Responsibility Principle*).

### 4.1 Diagram Kelas OOP (Class Hierarchy)

```mermaid
classDiagram
    class Game {
        +state: str
        +run()
        +handle_events()
        +update(dt)
        +draw()
    }

    class Player {
        +pos: Vector2
        +vel: Vector2
        +hp: float
        +shield: float
        +hardpoints: list~HardpointSlot~
        +handle_input(keys, mouse_pos)
        +trigger_dash()
        +fire_weapons()
        +take_damage(amount)
    }

    class HardpointSlot {
        +index: int
        +local_offset: Vector2
        +weapon: BaseWeapon
        +mount(weapon)
        +unmount()
    }

    class BaseWeapon {
        <<abstract>>
        +name: str
        +damage: float
        +fire_rate: float
        +cooldown_timer: float
        +update(dt)
        +can_fire() bool
        +fire(barrel_pos, dir, group)*
        +upgrade()
    }

    class GatlingGun {
        +fire()
    }
    class PlasmaShotgun {
        +pellet_count: int
        +fire()
    }
    class LaserBeam {
        +fire()
    }
    class MissilePod {
        +aoe_radius: float
        +fire()
    }
    class TeslaArc {
        +fire()
    }

    class BaseEnemy {
        <<abstract>>
        +pos: Vector2
        +hp: float
        +speed: float
        +damage: float
        +apply_separation(neighbors)
        +take_damage(amount)
        +die()
        +update(dt, player_pos)
    }

    class SwarmDrone
    class RusherBug
    class TankMech
    class ShooterTurret
    class BossDreadnought

    BaseWeapon <|-- GatlingGun
    BaseWeapon <|-- PlasmaShotgun
    BaseWeapon <|-- LaserBeam
    BaseWeapon <|-- MissilePod
    BaseWeapon <|-- TeslaArc

    BaseEnemy <|-- SwarmDrone
    BaseEnemy <|-- RusherBug
    BaseEnemy <|-- TankMech
    BaseEnemy <|-- ShooterTurret
    BaseEnemy <|-- BossDreadnought

    Player *-- HardpointSlot : 6 Hardpoints
    HardpointSlot o-- BaseWeapon : Mounts
    Game *-- Player
    Game *-- BaseEnemy
    Game *-- BaseWeapon
```

### 4.2 Pembuktian Penerapan 4 Pilar OOP

#### 1. Encapsulation (Enkapsulasi)
- Variabel internal seperti sisa waktu cooldown (`cooldown_timer`), durasi kebal (`i_frames`), dan status shield dilindungi dan hanya dimodifikasi melalui metode terkontrol seperti `update(dt)`, `trigger_dash()`, dan `take_damage()`.
- Data spesifikasi senjata dikemas dalam metode `get_info()` untuk menyuplai informasi ke antarmuka toko tanpa mengekspos variabel internal secara bebas.

#### 2. Inheritance (Pewarisan)
- **Sistem Senjata:** `BaseWeapon` menjadi kelas induk dari seluruh varian senjata (`GatlingGun`, `PlasmaShotgun`, `LaserBeam`, `MissilePod`, `TeslaArc`). Semua atribut umum (leveling, biaya upgrade, spread, kecepatan peluru) diwarisi secara otomatis.
- **Sistem Musuh:** `BaseEnemy` mewarisi fungsi sprite Pygame dan menjadi kelas induk bagi `SwarmDrone`, `RusherBug`, `TankMech`, `ShooterTurret`, dan `BossDreadnought`.

#### 3. Polymorphism (Polimorfisme)
- Metode `fire()` pada kelas `BaseWeapon` didefinisikan sebagai metode abstrak (`@abstractmethod`). Setiap kelas turunan meng-override metode ini dengan implementasi penembakan yang unik:
  - `GatlingGun`: Peluru tunggal frekuensi tinggi dengan deviasi sudut acak.
  - `PlasmaShotgun`: Kelongsong multi-pelet dalam formasi kerucut (*cone spread*).
  - `LaserBeam`: Peluru berkecepatan tinggi dengan atribut tembus (*piercing*).
  - `MissilePod`: Roket bertenaga dorong dengan ledakan area radius (*AOE explosion*).
- Kelas `Player` dapat mengeksekusi `weapon.fire()` untuk seluruh slot hardpoint tanpa perlu mengetahui jenis spesifik senjata yang terpasang (*uniform interface*).

#### 4. Abstraction & Composition (Abstraksi & Komposisi)
- **Komposisi (`has-a` relationship):** Mech tidak mewarisi senjata, melainkan *memiliki* 6 slot `HardpointSlot`, dan setiap slot *memiliki* satu instance `BaseWeapon`. Hal ini memberikan fleksibilitas tinggi bagi pemain untuk mencopot, memasang, dan menukar senjata secara modular.

---

## 5. MATEMATIKA & FISIKA GAME 2D

### 5.1 Perhitungan Delta Time ($\Delta t$)
Untuk memastikan gerakan game berjalan dengan kecepatan fisik yang identik pada semua spesifikasi monitor (60 Hz, 144 Hz, atau terjadi penurunan performa), semua kalkulasi jarak dan waktu menggunakan perkalian dengan Delta Time:

$$\vec{P}_{baru} = \vec{P}_{lama} + \vec{V} \cdot \Delta t$$

$$\vec{V}_{baru} = \vec{V}_{lama} + \vec{A} \cdot \Delta t$$

Di mana:
- $\vec{P}$ = Posisi vektor objek (`pygame.math.Vector2`)
- $\vec{V}$ = Kecepatan vektor (*velocity*) dalam satuan pixel/detik
- $\vec{A}$ = Akselerasi vektor dalam satuan pixel/detik$^2$
- $\Delta t$ = Selang waktu antar-frame dari `Clock.tick(60) / 1000.0`

### 5.2 Trigonometri Bidikan Mouse 360°
Arah hadap turret dan orientasi tembakan dihitung menggunakan fungsi invers tangen dua argumen (`atan2`):

$$\Delta x = X_{mouse} - X_{mech}, \quad \Delta y = Y_{mouse} - Y_{mech}$$

$$\theta = \text{atan2}(\Delta y, \Delta x)$$

$$\hat{D}_{aim} = \begin{pmatrix} \cos(\theta) \\ \sin(\theta) \end{pmatrix}$$

Vektor satuan arah $\hat{D}_{aim}$ dinormalisasi sehingga memiliki panjang 1, kemudian dikalikan dengan konstanta kecepatan peluru `bullet_speed`.

### 5.3 Transformasi Koordinat Moncong Hardpoint (Matriks Rotasi 2D)
Senjata terpasang di bodi mech dengan koordinat offset lokal relatif terhadap pusat mech: $(x_{offset}, y_{offset})$. Ketika turret mech berotasi sebesar sudut $\theta$, posisi moncong senjata di koordinat arena dunia (*World Space*) dihitung menggunakan transformasi rotasi 2D:

$$\begin{pmatrix} x'_{offset} \\ y'_{offset} \end{pmatrix} = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} \begin{pmatrix} x_{offset} \\ y_{offset} \end{pmatrix}$$

$$\vec{P}_{barrel} = \vec{P}_{mech} + \begin{pmatrix} x'_{offset} \\ y'_{offset} \end{pmatrix}$$

### 5.4 Deteksi Tabrakan 2D (AABB vs Circle Collision)
Untuk proyektil dan entitas musuh bertubuh bulat, tabrakan dihitung menggunakan jarak kuadrat Euclidean untuk menghindari operasi akar kuadrat (`sqrt`) yang membebani CPU:

$$\text{Jarak}^2 = (X_1 - X_2)^2 + (Y_1 - Y_2)^2$$

$$\text{Tabrakan Terjadi} \iff \text{Jarak}^2 \le (R_1 + R_2)^2$$

### 5.5 Algoritma Separasi Boids (Penghindaran Tumpukan Musuh)
Agar kawanan musuh tidak menumpuk menjadi satu titik saat mengejar pemain, diterapkan gaya tolak-menolak (*Separation Force*):

$$\vec{F}_{sep} = \sum_{j=1}^{N} \frac{\vec{P}_{self} - \vec{P}_{neighbor_j}}{\|\vec{P}_{self} - \vec{P}_{neighbor_j}\| \cdot d_{ratio}}$$

Gaya ini ditambahkan ke vektor arah utama menuju pemain, menghasilkan pergerakan kawanan yang mengalir alami mengelilingi pemain.

---

## 6. SISTEM MODULAR SENJATA & HARDPOINTS

Mech dilengkapi dengan 6 titik slot hardpoint terdistribusi secara simetris:
1. **Slot 0 (Left Front Wing):** Offset `Vector2(16, -26)`
2. **Slot 1 (Right Front Wing):** Offset `Vector2(16, 26)`
3. **Slot 2 (Left Main Hardpoint):** Offset `Vector2(-4, -36)`
4. **Slot 3 (Right Main Hardpoint):** Offset `Vector2(-4, 36)`
5. **Slot 4 (Center Core Turret):** Offset `Vector2(22, 0)`
6. **Slot 5 (Rear Ordnance Pod):** Offset `Vector2(-18, 0)`

### Karakteristik Senjata:
| Senjata | Laju Tembak | Kerusakan Dasar | Kecepatan Peluru | Fitur Khusus |
| :--- | :---: | :---: | :---: | :--- |
| **Gatling Cannon** | 9.0 / detik | 14.0 | 820 px/s | Tembakan otomatis beruntun, deviasi sudut 6° |
| **Plasma Shotgun** | 1.8 / detik | 22.0 | 720 px/s | 5-9 pelet menyebar kerucut, daya tolak (*knockback*) masif |
| **Plasma Rail-Laser**| 1.4 / detik | 45.0 | 1150 px/s | Sinar piercing yang menembus 4 musuh sekaligus |
| **Havoc Missile Pod**| 0.8 / detik | 85.0 | 460 px/s | Roket berakselerasi dengan ledakan AOE radius 90 px |
| **Tesla Arc Emitter**| 5.5 / detik | 18.0 | 650 px/s | Pelepasan muatan listrik busur frekuensi tinggi |

---

## 7. DESAIN AI MUSUH & SKALASI GELOMBANG

### 7.1 Varian Musuh
1. **Swarm Drone:**
   - HP: 26 (skalasi per wave), Kecepatan: 210 px/s, Damage: 8.
   - Perilaku: Menyerbu langsung dengan algoritma separasi boids.
2. **Rusher Bug:**
   - HP: 65, Kecepatan: 150 px/s (Mode patroli) $\rightarrow$ 420 px/s (Mode serbuan kilat).
   - Perilaku: Berhenti 0.45 detik untuk bersiap saat mendekati pemain, lalu melakukan *charge* lurus berkecepatan tinggi.
3. **Tank Mech:**
   - HP: 220, Kecepatan: 90 px/s, Damage: 25.
   - Perilaku: Menyerap tembakan di garis depan sebagai perisai berjalan.
4. **Shooter Turret:**
   - HP: 85, Kecepatan: 120 px/s.
   - Perilaku: Menjaga jarak ideal 380 px (*kiting*), berhenti berkala untuk menembakkan proyektil plasma merah ke arah pemain.
5. **Boss Dreadnought (Wave 5):**
   - HP: 1600+, Kecepatan: 75 px/s, Radius: 56 px.
   - Serangan Khusus:
     - *Radial Bullet Hell:* Menyemburkan 16 peluru membentuk lingkaran sempurna 360°.
     - *Burst Aim:* Menembakkan 3 bola energi berkecepatan tinggi langsung ke arah pemain.
     - *Minion Summon:* Memanggil kawanan *Swarm Drone* sebagai unit pengawal.

### 7.2 Kurva Skalasi Wave (Difficulty Curve)
- **Wave 1:** 100% Swarm Drone (Pengenalan mekanisme gerak & tembak).
- **Wave 2:** 65% Swarm Drone, 35% Rusher Bug (Pengenalan ancaman kecepatan).
- **Wave 3:** 40% Swarm Drone, 35% Rusher Bug, 25% Tank Mech (Tantangan ketahanan musuh).
- **Wave 4:** Kombinasi seimbang Swarm, Rusher, Tank, dan Shooter Turret (Pertarungan arena penuh).
- **Wave 5:** Kemunculan Boss Dreadnought dengan sirene alarm dan bar HP masif di sisi atas layar.

---

## 8. SISTEM EKONOMI, TOKO INTER-WAVE, & BALANCING

### 8.1 Siklus Ekonomi Nanite Scrap
Musuh menjatuhkan kristal Scrap saat tereliminasi:
- Swarm Drone: 1 Scrap
- Rusher Bug: 3 Scrap
- Tank Mech: 8 Scrap
- Shooter Turret: 5 Scrap
- Boss Dreadnought: 80 Scrap

### 8.2 Modul Upgrade Toko:
- **Peningkatan Senjata Terpasang:** Meningkatkan damage sebesar +35% dan laju tembak +15% per level (Maksimal Level 5).
- **Titanium Armor Plating:** Menambah ketahanan pengurangan kerusakan (*Damage Reduction*) sebesar +12 Armor.
- **Overdrive Thrusters:** Meningkatkan kecepatan manuver pemain sebesar +14%.
- **Expanded Shield Matrix:** Menambah kapasitas perisai sebesar +25 poin.
- **Magnetic Harvester:** Memperluas radius penarik scrap +35% dan melipatgandakan pendapatan scrap +15%.
- **Nanite Field Repair:** Memulihkan 40 HP lambung secara instan di saat kritis.
- **Fitur Reroll:** Mengacak ulang etalase toko seharga 20 Scrap (bertambah 10 Scrap setiap kali digunakan).

---

## 9. PANDUAN TANYA-JAWAB UJIAN AKADEMIK (UTS / UAS)

Bagian ini disusun khusus sebagai panduan persiapan saat mahasiswa mempresentasikan proyek ini di hadapan dosen penguji mata kuliah Game Programming:

### Q1: "Mengapa game loop harus menggunakan Delta Time ($dt$), dan apa akibatnya jika tidak digunakan?"
> **Jawaban:**  
> "Delta time ($dt$) adalah selisih waktu nyata antara frame sebelumnya dengan frame saat ini yang dihitung dari `clock.tick(60) / 1000.0`.  
> Jika kita tidak menggunakan $dt$ dan menulis kode seperti `pos.x += 5`, maka di komputer berspesifikasi tinggi (misalnya layar 144 Hz atau 240 FPS), karakter akan bergerak 4 kali lebih cepat dibanding di komputer standar 60 Hz.  
> Dengan mengalikan kecepatan dengan $dt$ (`pos += vel * dt`), kecepatan karakter menjadi konstan dalam satuan **pixel per detik** di semua perangkat tanpa terpengaruh fluktuasi framerate."

### Q2: "Di mana letak penerapan Polimorfisme pada kode game ini?"
> **Jawaban:**  
> "Polimorfisme diterapkan pada class abstrak `BaseWeapon`. Class ini mendefinisikan metode abstrak `fire()`. Setiap class turunan seperti `GatlingGun`, `PlasmaShotgun`, `LaserBeam`, dan `MissilePod` mengimplementasikan metode `fire()` dengan logika uniknya sendiri.  
> Pada class `Player`, ketika pemain menembak, player cukup memanggil `slot.weapon.fire()` secara seragam untuk seluruh senjata tanpa perlu mengecek `if type == 'Gatling'` atau `elif type == 'Shotgun'`. Program secara otomatis menjalankan metode yang sesuai dengan objek senjata yang terpasang."

### Q3: "Bagaimana cara rotasi laras senjata menghadap mouse dihitung?"
> **Jawaban:**  
> "Kami menggunakan trigonometri fungsi invers tangen `math.atan2(dy, dx)`, di mana `dy` adalah selisih koordinat Y mouse dengan Y mech, dan `dx` adalah selisih koordinat X.  
> `atan2` secara otomatis menangani tanda kuadran kartesius dan mencegah error pembagian nol saat $\Delta x = 0$. Sudut radian yang dihasilkan kemudian digunakan untuk menghitung vektor satuan arah peluru $\begin{pmatrix} \cos\theta \\ \sin\theta \end{pmatrix}$ serta merotasi offset posisi moncong hardpoint melalui matriks rotasi 2D."

### Q4: "Mengapa game ini tidak menggunakan file gambar eksternal (.png) pada tahap awal?"
> **Jawaban:**  
> "Kami menerapkan teknik **Procedural Geometric Rendering**. Semua entitas (bodi mech, kubah turret, varian musuh, peluru, dan partikel neon) digambar secara matematis menggunakan poligon, lingkaran, dan blending surface alpha pada Pygame.  
> Keunggulan akademisnya adalah:
> 1. Menghilangkan ketergantungan aset luar (*zero-dependency setup*), sehingga program terjamin 100% langsung dapat dijalankan oleh dosen tanpa risiko file path error atau asset missing.
> 2. Memperlihatkan pemahaman konsep grafis dasar, rotasi matriks titik koordinat, dan render pipeline tingkat rendah (*low-level graphics*).  
> Struktur kode kami tetap mengadopsi subclass `pygame.sprite.Sprite` standar, sehingga jika ingin mengganti grafik dengan sprite sheet `.png` di masa mendatang, cukup mengganti atribut `self.image` tanpa merombak arsitektur logika game."

---

*Dokumen ini disusun sebagai bagian dari pemenuhan Tugas dan Ujian Praktikum Perancangan Program Game.*
