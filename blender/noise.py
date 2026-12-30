import sys; sys.argv=['x']; src=open('/tmp/pano/stone.py').read(); src=src[:src.index('h=fbm(4,1')].replace('N=1024','N=512'); exec(src)
c=[fbm(4,s,5,.5) for s in(201,301,401)]; c=[np.clip((x-x.mean())/x.std()*.17+.5,0,1) for x in c]  # 平均 .5、標準差 .17
cv2.imwrite('/tmp/site3/assets/noise.jpg',(np.stack(c[::-1],-1)*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,94])
