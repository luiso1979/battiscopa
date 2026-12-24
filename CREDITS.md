# Da dove viene la roba

Modelli, tessuti, legni e cielo sono di **Poly Haven** (polyhaven.com), licenza CC0: arredi, piante, attrezzi, frutta, libri, il palazzo fuori dalla finestra (*Palermo Square*).
Cartone, cuoio, metallo, plastica e gomma sono di **ambientCG** (ambientcg.com), licenza CC0.
Le case, i mobili fatti su misura, le macchinine, i percorsi, i tappeti e il codice sono stati scritti per questo gioco.

I **suoni** sono registrazioni vere pubblicate su freesound.org con licenza CC0 1.0: l'elenco completo, con gli autori, è in fondo. Le copie usate vengono da due raccolte su Hugging Face, FSD50K (Fonseca e altri, CC BY 4.0 la raccolta, CC0 i ritagli presi) e LAION-640K.
La **musica** è di Komiku e Loyalty Freak Music, due nomi della stessa persona (loyaltyfreakmusic.com), licenza CC0 1.0 dichiarata sul suo sito per ogni album:

| Dove si sente | Brano | Album |
|---|---|---|
| Menu, box | Title screen !, Choose your kart ! | Incredible Kart Game (Komiku) |
| Appartamento | Rock'n Roll Circuit | Incredible Kart Game |
| Loft | High Technologic Beat Explosion | ROBOT DANCE ! (Loyalty Freak Music) |
| Cantiere | Punk Rock Circuit | Incredible Kart Game |
| Villetta del playboy | Grab A Partner | ROLLER DISCO DANCE DANCE !! (Loyalty Freak Music) |
| Casale | Country Circuit | Incredible Kart Game |
| Baita di Natale | Hyper Jingle Bells | HOLIDAY SEASON SONGS !! (Loyalty Freak Music) |
| Villa stregata | Monster Parade | Witchy, Batty, Spooky, Halloween In September !! (Loyalty Freak Music) |
| Boss | Boss Fight Circuit | Incredible Kart Game |
| Arrivo | You Win !! Impressive !!, You lose... Thanks for participating !! | Incredible Kart Game |

I **corpi** delle persone vengono dalla rete umana di **MakeHuman** (makehumancommunity.org), con le sue forme e i pesi delle ossa, licenza CC0 1.0: la copia usata è quella dentro il programma MPFB, dove il file `LICENSE.ASSETS.md` lo dichiara. Vestiti, scarpe, cappelli, telecomandi e capelli sono costruiti qui (`pipeline/persone.py`, `pipeline/scarpe.py`). Le stoffe sono di Poly Haven (caban, cotton_jersey, crepe_satin, gingham_check, hessian_230, knitted_fleece, polar_fleece, quatrefoil_jacquard_fabric, ribbed_corduroy, rough_linen, velour_velvet), tranne fiorellini, tartan, maglia norvegese e pelle, che li disegna un programma (`pipeline/tessuti.py`, `pipeline/natale.py`).

Caratteri: Barlow Condensed, Pacifico, Bowlby One, Racing Sans One, Rubik Mono One (SIL Open Font License); Permanent Marker (Apache License 2.0).

Strumenti usati per preparare i dati, non inclusi nel gioco: Blender (bpy), xatlas, Intel Embree, Intel Open Image Denoise, NumPy, Pillow.

Marchi, squadre e sponsor sulle macchinine sono inventati. I poster della villetta, le carte da regalo e le montagne della baita, i ritratti e le carte da parati della villa stregata li disegna un programma (`pipeline/manifesti.py`, `pipeline/natale.py`, `pipeline/stregata.py`).

## Casa per casa

<!-- case: scritto da pipeline/crediti.py -->
**Appartamento.** Poly Haven, cielo: palermo_square. Modelli: Ukulele_01, alarm_clock_01, all_purpose_cleaner, bananas, baseball_01, boombox, carved_wooden_elephant, ceramic_vase_01, ceramic_vase_02, ceramic_vase_04, chess_set, desk_lamp_arm_01, dining_chair_02, dustpan, fancy_picture_frame_01, fishermans_hat, food_apple_01, food_lime_01, gamepad, hanging_picture_frame_01, hanging_picture_frame_02, jug_01, lemon, measuring_tape_01, mid_century_lounge_chair, modern_arm_chair_01, modern_ceiling_lamp_01, modern_coffee_table_01, modern_wooden_cabinet, ornate_mirror_01, plastic_broom, pliers, pot_enamel_01, potted_plant_01, potted_plant_02, potted_plant_04, round_wooden_table_01, rubber_boots, rubber_duck_toy, screwdriver, screwdrivers_02, small_wooden_table_01, standing_picture_frame_01, stationery_supplies, tea_set_01, throw_pillows_01, vintage_electric_kettle, vintage_suitcase, wicker_basket_01, wicker_basket_02, wooden_bowl_01, wooden_cutting_board, wooden_display_shelves_01, wooden_stool_01, wooden_table_02. Materiali: ash_veneer, beige_wall_001, cotton_jersey, curly_teddy_natural, hessian_230, long_white_tiles, marble_01, natural_walnut_veneer, oak_veneer_01, patterned_terracotta_tiling, plywood, poly_wool_herringbone, rough_linen, terrazzo_tiles. ambientCG: Cardboard004.

**Loft.** Poly Haven, cielo: kloofendal_48d_partly_cloudy_puresky. Modelli: ArmChair_01, Barrel_01, Television_01, barrel_03, bench_vice_01, ceramic_vase_01, ceramic_vase_02, ceramic_vase_04, covered_car, dartboard, dining_table, fire_alarm, hand_truck, hanging_industrial_lamp, industrial_coffee_table, industrial_pipe_lamp, jug_01, korean_fire_extinguisher_01, metal_jerrycan, metal_stool_02, metal_tool_chest, metal_toolbox, old_drill_press, old_tyre, pachira_aquatica_01, pot_enamel_01, rollershutter_door, sofa_02, steel_frame_shelves_01, steel_frame_shelves_03, vintage_electric_kettle, wall_clock, wooden_bowl_01, wooden_crate_01, wooden_crate_02, wooden_cutting_board. Materiali: beige_wall_001, brown_leather, brown_planks_03, concrete_floor_worn_001, hessian_230, long_white_tiles, natural_walnut_veneer, painted_brick, red_brick_03. ambientCG: Concrete034, DiamondPlate008C.

**Cantiere.** Poly Haven, cielo: kloofendal_43d_clear_puresky. Modelli: Drill_01, caged_hanging_light, cardboard_box_01, cement_bag, flood_lights, hand_truck, industrial_pastic_container, metal_toolbox, multi_cleaner_5_litre, plastic_container, plastic_crate_01, plastic_crate_02, sledgehammer_01, spray_paint_bottles, trashbag, trowel_01, wooden_broom, wooden_bucket_02, wooden_ladder. Materiali: brick_wall_001, concrete_debris, dirty_concrete, hacked_concrete, plastered_wall_04, raw_plank_wall, red_brick_plaster_patch_02, rough_wood, white_rough_plaster, wood_floor. ambientCG: Cardboard004, Concrete034.

**Villetta del playboy.** Poly Haven, cielo: belfast_sunset_puresky. Modelli: Chandelier_03, ClassicNightstand_01, Ottoman_01, Television_01, antique_ceramic_vase_01, bar_chair_round_01, brass_vase_01, bronze_shark_statue, lambis_shell, modern_ceiling_lamp_01, modern_wooden_cabinet, portable_cassette_player, potted_plant_02. Materiali: beige_wall_001, crepe_satin, curly_teddy_natural, dark_paneled_wood, floral_jacquard, herringbone_parquet, hessian_230, leather_white, oak_veneer_01, rosewood_veneer1, stacked_stone_wall, velour_velvet, walnut_veneer. ambientCG: Marble012.

**Casale.** Poly Haven, cielo: farm_sunset. Modelli: CheeseBox_01, brass_pan_01, brass_pot_01, brass_pot_02, ceramic_pot, compost_bags, concrete_cat_statue, dandelion_01, garden_gnome, garden_hose_wall_mounted_01, grass_medium_01, horse_head, industrial_wall_sconce, jug_01, metal_jug, old_tyre, outdoor_table_chair_set_01, painted_wooden_chair_02, picke_dirty_01, planter_box_02, planter_pot_clay, rock_07, rock_09, rusted_spade_01, shrub_02, spinning_wheel_01, stone_01, sweet_potato, tree_stump_02, vintage_cabinet_01, watering_can_metal_01, weed_plant_02, wicker_basket_01, wicker_basket_02, wine_barrel_01, wooden_axe, wooden_broom, wooden_bucket_01, wooden_crate_01, wooden_spoon, yellow_onion. Materiali: clay_roof_tiles_02, dirt_floor, floor_bricks_02, grass_path_2, gravel_floor_02, old_planks_02, old_stone_wall, plastered_stone_wall, rough_wood, rustic_stone_wall_02, terracotta_floor_tiles, thatch_roof_angled, weathered_brown_planks, withered_grass, wood_planks_dirt, worn_plaster_wall, yellow_plaster.

**Baita di Natale.** Poly Haven, cielo: qwantani_night_puresky. Modelli: Rockingchair_01, antique_ceramic_vase_01, barrel_stove, book_encyclopedia_set_01, carrot_cake, carved_wooden_plate, chess_set, fancy_picture_frame_01, fir_sapling_medium, jug_01, mantel_clock_01, painted_wooden_bench, painted_wooden_cabinet, painted_wooden_chair_01, painted_wooden_nightstand, painted_wooden_shelves, painted_wooden_sofa, painted_wooden_stool, rubber_boots, strawberry_chocolate_cake, tea_set_01, vintage_oil_lamp, vintage_suitcase, wicker_basket_01, wooden_bucket_02, wooden_lantern_01. Materiali: curly_teddy_natural, gingham_check, hessian_230, knitted_fleece, old_planks_02, plastered_stone_wall, rough_wood, stone_wall, tree_bark_03, wood_plank_wall, wood_planks. ambientCG: Ice002, Snow010A.

**Villa stregata.** Poly Haven, cielo: kloppenheim_02_puresky. Modelli: Chandelier_01, Chandelier_02, ClassicConsole_01, GothicCabinet_01, WoodenChair_01, antique_estoc, barrel_stove, brass_goblets, brass_pot_01, brass_pot_02, dead_quiver_trunk, gothic_statue, kite_shield, large_castle_door, magnifying_glass_01, mantel_clock_01, marble_bust_01, metal_jug, ornate_mirror_01, painted_wooden_chair_02, street_rat, treasure_chest, vintage_grandfather_clock_01, vintage_wooden_drawer_01, wine_barrel_01, wooden_bookshelf_worn, wooden_ladder_02. Materiali: castle_wall_slates, checkered_pavement_tiles, dark_paneled_wood, dark_wood, floral_jacquard, hessian_230, monastery_stone_floor, old_planks_02, rock_wall_08, rough_linen, rough_wood, stone_tile_wall, velour_velvet, worn_cracked_plaster, worn_plaster_wall. ambientCG: Wood066.
<!-- fine -->

**Banco da lavoro.** Poly Haven, cielo: palermo_square. Modelli: combination_wrench, measuring_tape_01, pliers, screwdriver. Materiali: old_wooden_floor_01. Motori, telai, gomme, antenne, radio e macchinine sono costruiti qui (`pipeline/banco.py`), le livree dipinte da un programma (`pipeline/vernici.py`, `pipeline/livree_premio.py`).

## Suoni

<!-- suoni: scritto da pipeline/crediti.py -->
**13GPanska_David_Koci**: [brushing carpet](https://freesound.org/s/377859/)

**aglinder**: [Water Splash 01](https://freesound.org/s/264483/)

**Anthousai**: [hit - wooden 01](https://freesound.org/s/406273/), [hit - wooden 07](https://freesound.org/s/406275/), [hit - peanut can 02](https://freesound.org/s/540198/)

**bajko**: [sfx snowball hit-02](https://freesound.org/s/378059/)

**Bansemer**: [Clock-grandfather-ticks & striking once](https://freesound.org/s/35687/)

**be_a_hero_not_a_patriot**: [brick, scrapes and hits, construction](https://freesound.org/s/513001/)

**Bricklover**: [Snowball Smash 1](https://freesound.org/s/560961/)

**cbakos**: [Kicking empty paint can 5](https://freesound.org/s/200370/), [Spray Paint Shake Once](https://freesound.org/s/200371/), [Spray Paint Shake Slow Five](https://freesound.org/s/200376/)

**ChemiCatz**: [bike brake2](https://freesound.org/s/267904/)

**Cinetony**: [Tawny owl call](https://freesound.org/s/558214/)

**cjolley**: [wet tile rub squeaks](https://freesound.org/s/567079/)

**cyoung510**: [can-drop-13](https://freesound.org/s/548247/)

**D4XX**: [Bosch cordless screwdriver](https://freesound.org/s/541908/)

**domestophonics**: [Toy car passing by](https://freesound.org/s/420403/)

**drivr3joe**: [TennisBallBounce](https://freesound.org/s/533410/)

**Exacom**: [RC Transmitter Start-Up Beeps](https://freesound.org/s/262770/)

**FullMetalJedi**: [Plastic Bucket](https://freesound.org/s/530130/)

**hookhead**: [toycarwheels](https://freesound.org/s/16031/)

**IlseHimschoot**: [Sound of Roomba robot vacuum cleaner cleaning and entering the battery station](https://freesound.org/s/495547/)

**ivolipa**: [Construction Site Pickhammer](https://freesound.org/s/337096/)

**Joao_Janz**: [Glass Bottle Hit 1 1](https://freesound.org/s/485149/), [Glass Bottle Hit 2 6](https://freesound.org/s/485157/)

**JoeNovice**: [CardboardBoxes_05](https://freesound.org/s/215476/)

**jomse**: [PlasticImpactA9](https://freesound.org/s/525099/)

**KCJones321**: [Shoe Dropping](https://freesound.org/s/411198/)

**Keegan_Miner**: [putting in batteries](https://freesound.org/s/474584/)

**klangkonserve**: [RippingCloth4](https://freesound.org/s/172622/)

**LanDub**: [Gale Wind](https://freesound.org/s/181935/)

**LightDJ**: [Book Dropping 2](https://freesound.org/s/267482/)

**Mar.Sounds**: [Marbles Hitting each other](https://freesound.org/s/628997/)

**mjvilches**: [Item Drop Plastic 003](https://freesound.org/s/361659/)

**N.A.N.I.**: [plastic bucket drop](https://freesound.org/s/128618/)

**nodzSound**: [Calculator Insert Batteries 02](https://freesound.org/s/506531/), [Calculator Insert Batteries 01](https://freesound.org/s/506532/)

**Nox_Sound**: [Ambiance Road City Far](https://freesound.org/s/465607/), [Fan Room](https://freesound.org/s/465613/), [Object Creaky Door](https://freesound.org/s/473577/), [Whoosh Rope](https://freesound.org/s/473583/), [Ambience Night Loop](https://freesound.org/s/482118/), [Foley Whoosh Clothes](https://freesound.org/s/495390/), [Ambiance Atmosphere Cave Loop](https://freesound.org/s/553080/), [Foley Object Fridge Motor Humming Loop Mono NTG4](https://freesound.org/s/556369/), [Foley Object Flashlight Headlamp SingleButton Mono](https://freesound.org/s/557505/), [Foley Object Flashlight Buttons Mono](https://freesound.org/s/557506/), [IR Forest 20m Stereo](https://freesound.org/s/558823/), [Ambiance Campfire Loop Stereo](https://freesound.org/s/558967/), [Foley Movement HighGrass Mono](https://freesound.org/s/559082/), [Foley Object Small Radio Interferences Mono](https://freesound.org/s/561847/), [Foley Object Small Radio Interference Loop Mono 02](https://freesound.org/s/561848/), [IR Garage Stairs Stereo](https://freesound.org/s/585738/), [IR Church Small 5m Stereo](https://freesound.org/s/585739/), [IR LivingRoom 5m Stereo](https://freesound.org/s/585743/), [Foley Object Snowboard Slide Loop Mono 01](https://freesound.org/s/612665/)

**OBXJohn**: [Tires on Gravel Road 2](https://freesound.org/s/251662/)

**OwlStorm**: [Fruit Impact 1](https://freesound.org/s/209012/), [Fruit Impact 2](https://freesound.org/s/209015/), [Fruit Impact 3](https://freesound.org/s/209018/)

**panmaterac**: [Rubber duck toy squeaking](https://freesound.org/s/201285/)

**pbimal**: [rubber-ball-00](https://freesound.org/s/534111/)

**purchasing102**: [SoccerBallKick](https://freesound.org/s/521825/)

**RavenWolfProds**: [Foley - Dropping bag of glass marbles](https://freesound.org/s/503668/)

**Rehanjo**: [Rooster](https://freesound.org/s/593612/)

**Reitanna**: [setting pencil down](https://freesound.org/s/215346/)

**rioforce**: [LEGO Brick Fall 6](https://freesound.org/s/233642/)

**RoofDog**: [Bikebell1](https://freesound.org/s/78969/)

**Rudmer_Rotteveel**: [Wood Creak Single V6](https://freesound.org/s/506661/), [Wood Creak Single V9](https://freesound.org/s/506664/)

**RutgerMuller**: [Wooden Door Squeaking Opened Slowly 3](https://freesound.org/s/104096/)

**SamuelGremaud**: [CITY - 2](https://freesound.org/s/460439/)

**semccab**: [squeak](https://freesound.org/s/154381/)

**sgrowe**: [Plastic Thud 4](https://freesound.org/s/342536/), [Plastic Thud 3](https://freesound.org/s/342537/), [Plastic Thud 1](https://freesound.org/s/342539/)

**Sheyvan**: [Impact: Wood 1 - Small Box](https://freesound.org/s/475193/), [Impact: Wood 2 - Small Box](https://freesound.org/s/475194/), [Impact: Wood 3 - Small Block](https://freesound.org/s/475272/), [Impact: Wood 4 - Small Blocks](https://freesound.org/s/475273/), [Impact: Stone](https://freesound.org/s/476117/), [Glassbottle Hit](https://freesound.org/s/496083/), [Impact: PVC](https://freesound.org/s/523287/), [PVC Jumps 1](https://freesound.org/s/523609/), [Carton Dropping](https://freesound.org/s/524842/), [Impact: Small Stone 1 (1)](https://freesound.org/s/568424/), [Impact - Skateboard 1 (1)](https://freesound.org/s/568428/), [Impact - Skateboard 1 (2)](https://freesound.org/s/568429/), [Impact - Skateboard 1 (4)](https://freesound.org/s/568431/), [Impact - Skateboard 1 (6)](https://freesound.org/s/568433/), [Impact - Skateboard 1 (7)](https://freesound.org/s/568434/), [Vehicle Wheels Trolley Medium 3](https://freesound.org/s/570025/), [Vehicle Wheels Trolley Medium 1](https://freesound.org/s/570027/), [Vehicle Wheels Trolley Medium 5](https://freesound.org/s/570031/), [Vehicle Wheels Trolley Medium on Wood 1](https://freesound.org/s/570065/), [Vehicle Wheels Trolley Medium on Wood 2](https://freesound.org/s/570073/)

**SieuAmThanh**: [Chuột07](https://freesound.org/s/397651/)

**Soundscape_Leuphana**: [20131204 Hammering Construction ZoomH2XY](https://freesound.org/s/209800/)

**SpaceJoe**: [Book Drop - 1](https://freesound.org/s/484897/), [Book Drop - 3](https://freesound.org/s/484899/)

**SpliceSound**: [Bathtub hits impacts, cantaloupe melon head](https://freesound.org/s/369881/)

**sturmankin**: [ceramic 12b squeakysportshoes shuffle tap threshold](https://freesound.org/s/272105/), [lino 12b squeakysportshoes shuffle threshold](https://freesound.org/s/272537/), [wood 12b squeaksportshoes shuffle](https://freesound.org/s/273381/)

**SwiftVector**: [Plastic Toy Car Crash / Impact](https://freesound.org/s/566117/)

**Tairblenn**: [medium wine glass](https://freesound.org/s/549900/)

**takeabeat**: [Griptape dragged across carpet](https://freesound.org/s/464121/)

**tlcolbe**: [Blowing Out Candle harsh](https://freesound.org/s/406643/)

**TRP**: [Wind, strong gusts, near window, winter, cold, 77mel, 11](https://freesound.org/s/577339/)

**UncleSigmund**: [toymotor](https://freesound.org/s/44058/)

**Unnecro**: [race countdown1](https://freesound.org/s/165991/)

**vandale**: [Wind3](https://freesound.org/s/379469/)

**vdr3**: [Old Clock - Loop](https://freesound.org/s/393695/)

**vibe_crc**: [water splash 10shots](https://freesound.org/s/50623/)

**whereareyousimon**: [Farmyard Atmos UK](https://freesound.org/s/521635/)

**Yin_Yang_Jake007**: [Cloth Tearing](https://freesound.org/s/415202/)

**Za-Games**: [Poker Chip Drop](https://freesound.org/s/540369/)

**zmobie**: [Basketball 3](https://freesound.org/s/319785/)
<!-- fine suoni -->
