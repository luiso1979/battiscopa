"""Scarica in assets_src/ tutto quello che serve a rifare la casa: Poly Haven e ambientCG (CC0), caratteri di Google Fonts. Circa 650 MB.
Uso: python3 fetch.py            tutto
     python3 fetch.py altro      solo cielo, legni 8K, copertine, ambientCG e caratteri"""
from radice import RADICE
import json, os, sys, zipfile, urllib.request, concurrent.futures as cf
SRC=os.environ.get('SRC_DIR',RADICE+'assets_src'); UA={'User-Agent':'Mozilla/5.0 (rc-house build)'}
MODELS={ # id: risoluzione
 'modern_coffee_table_01':'2k','modern_wooden_cabinet':'2k','modern_arm_chair_01':'2k','mid_century_lounge_chair':'2k','wooden_display_shelves_01':'1k','side_table_01':'1k',
 'drawer_cabinet':'1k','wooden_table_02':'2k','dining_chair_02':'2k','round_wooden_table_01':'2k','small_wooden_table_01':'1k','side_table_tall_01':'1k','wooden_stool_01':'1k',
 'potted_plant_01':'1k','potted_plant_02':'1k','potted_plant_04':'2k','wicker_basket_01':'1k','wicker_basket_02':'1k','cardboard_box_01':'2k','dirty_football':'2k','baseball_01':'1k',
 'rubber_duck_toy':'1k','gamepad':'1k','chess_set':'1k','book_encyclopedia_set_01':'1k','binder_notebook':'1k','boombox':'1k','throw_pillows_01':'1k',
 'standing_picture_frame_01':'1k','hanging_picture_frame_01':'1k','hanging_picture_frame_02':'1k','fancy_picture_frame_01':'1k','ornate_mirror_01':'1k','modern_ceiling_lamp_01':'1k',
 'desk_lamp_arm_01':'1k','tea_set_01':'1k','jug_01':'1k','pot_enamel_01':'1k','wooden_bowl_01':'1k','wine_bottles_01':'1k','food_apple_01':'1k','food_lime_01':'1k','lemon':'1k',
 'ceramic_vase_01':'1k','ceramic_vase_02':'1k','ceramic_vase_04':'1k','rubber_boots':'1k','plastic_broom':'1k','dustpan':'1k','all_purpose_cleaner':'1k','multi_cleaner_bottle':'1k',
 'Ukulele_01':'1k','vintage_suitcase':'1k','measuring_tape_01':'1k','screwdriver':'1k','screwdrivers_02':'1k','pliers':'1k','stationery_supplies':'1k','vintage_electric_kettle':'1k',
 'wooden_cutting_board':'1k','carved_wooden_elephant':'1k','alarm_clock_01':'1k','medical_tape':'1k','fishermans_hat':'1k','croissant':'1k','lightbulb_led':'1k','bananas':'1k'}
TEX={'herringbone_parquet':'4k','laminate_floor_02':'2k','interior_tiles':'2k','floor_tiles_06':'2k','marble_01':'2k','long_white_tiles':'1k','beige_wall_001':'2k','rough_linen':'2k','poly_wool_herringbone':'2k',
 'caban':'1k','curly_teddy_natural':'2k','polar_fleece':'1k','cotton_jersey':'1k','oak_veneer_01':'2k','white_oak_veneer':'1k','plywood':'2k','ash_veneer':'1k','terrazzo_tiles':'2k','patterned_terracotta_tiling':'1k','waffle_pique_cotton':'1k','hessian_230':'1k','wood_floor':'2k','natural_walnut_veneer':'1k'}
def get(u,p):
    if os.path.exists(p) and os.path.getsize(p)>0: return
    os.makedirs(os.path.dirname(p),exist_ok=True)
    for k in range(4):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=120).read(); open(p,'wb').write(d); return
        except Exception as e: err=e
    print('FALLITO',u,err)
def js(u): return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read())
jobs=[]
def model(i,r):
    f=js(f'https://api.polyhaven.com/files/{i}')['gltf']; r=r if r in f else sorted(f)[0]; g=f[r]['gltf']; d=f'{SRC}/models/{i}'
    out=[(g['url'],f'{d}/{i}.gltf')]
    for k,v in g['include'].items(): out.append((v['url'],f'{d}/{k}'))
    return out
def tex(i,r):
    f=js(f'https://api.polyhaven.com/files/{i}'); out=[]
    for m,names in {'diff':('Diffuse','diff','Color','diffuse','col_01','col_1','col'),'nor':('nor_gl',),'arm':('arm',),'rough':('Rough',),'disp':('Displacement',)}.items():
        for n in names:
            if n in f:
                rr=r if r in f[n] else sorted(f[n])[-1]; q=f[n][rr]; e='jpg' if 'jpg' in q else 'png'; out.append((q[e]['url'],f'{SRC}/tex/{i}/{m}.{e}')); break
        else:
            if m in('diff','nor'): print('manca',i,m,list(f)[:20])
    return out
PH='https://api.polyhaven.com/files/'
COPERTINE=('book_hardcover_01_cover','book_softcover_01_cover','catalogue_hardcover_01_cover','magazine_01_cover')
FONT={'ofl/barlowcondensed':('BarlowCondensed-Bold','BarlowCondensed-ExtraBoldItalic','BarlowCondensed-SemiBold'),'ofl/bowlbyone':('BowlbyOne-Regular',),'ofl/pacifico':('Pacifico-Regular',),'ofl/racingsansone':('RacingSansOne-Regular',),'ofl/rubikmonoone':('RubikMonoOne-Regular',),'apache/permanentmarker':('PermanentMarker-Regular',)}
def altro():
    out=[(js(PH+'palermo_square')['hdri']['2k']['hdr']['url'],f'{SRC}/hdri/palermo_square_2k.hdr')]
    for i in ('oak_veneer_01','terrazzo_tiles'): f=js(PH+i); out+=[(f[m]['8k']['jpg']['url'],f'{SRC}/floor8k/{i}_{m}.jpg') for m in ('Diffuse','nor_gl','Rough')]
    f=js(PH+'decorative_book_set_01'); out+=[(f[k]['1k']['jpg']['url'],f'{SRC}/books/{k}.jpg') for k in f if k.startswith(COPERTINE)]
    out+=[(f'https://ambientcg.com/get?file={n}_1K-JPG.zip',f'{SRC}/acg/{n}.zip') for n in ACG]
    return out+[(f'https://raw.githubusercontent.com/google/fonts/main/{d}/{n}.ttf',f'{SRC}/fonts/{n}.ttf') for d,L in FONT.items() for n in L]
ACG=('Cardboard004','Leather037')
if __name__=='__main__':
    solo=sys.argv[1:]==['altro']
    with cf.ThreadPoolExecutor(8) as ex:
        if not solo:
            for r in list(ex.map(lambda a:model(*a),MODELS.items()))+list(ex.map(lambda a:tex(*a),TEX.items())): jobs+=r
        jobs+=altro(); print(len(jobs),'file'); list(ex.map(lambda a:get(*a),jobs))
    for n in ACG:
        with zipfile.ZipFile(f'{SRC}/acg/{n}.zip') as z: z.extractall(f'{SRC}/acg/{n}')
