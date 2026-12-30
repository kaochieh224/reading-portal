"""用 Blender 內附的 Open Image Denoise 去除光照貼圖雜訊"""
import ctypes as C,glob,os,numpy as np,bpy
import sysconfig; _d=os.path.join(sysconfig.get_paths()['purelib'],'bpy','lib')
def denoise(rgb):
    for n in('libtbb.so.12','libtbb.so'):
        f=os.path.join(_d,n)
        if os.path.exists(f): C.CDLL(f,mode=C.RTLD_GLOBAL)
    lib=os.path.join(os.path.dirname(_d),'OpenImageDenoise.dll') if os.name=='nt' else os.path.join(_d,'libOpenImageDenoise.so.2')
    L=C.CDLL(lib); P=C.c_void_p
    L.oidnNewDevice.restype=P; L.oidnNewFilter.restype=P; L.oidnNewFilter.argtypes=[P,C.c_char_p]; L.oidnCommitDevice.argtypes=[P]; L.oidnCommitFilter.argtypes=[P]; L.oidnExecuteFilter.argtypes=[P]
    L.oidnSetSharedFilterImage.argtypes=[P,C.c_char_p,P,C.c_int]+[C.c_size_t]*5; L.oidnSetFilterBool.argtypes=[P,C.c_char_p,C.c_bool]; L.oidnGetDeviceError.argtypes=[P,C.POINTER(C.c_char_p)]
    a=np.ascontiguousarray(rgb.astype(np.float32)); o=np.zeros_like(a); h,w=a.shape[:2]
    dv=L.oidnNewDevice(1); L.oidnCommitDevice(dv); f=L.oidnNewFilter(dv,b'RT'); L.oidnSetFilterBool(f,b'hdr',True)
    for n,x in((b'color',a),(b'output',o)): L.oidnSetSharedFilterImage(f,n,x.ctypes.data_as(P),3,w,h,0,0,0)
    L.oidnCommitFilter(f); L.oidnExecuteFilter(f); e=C.c_char_p(); L.oidnGetDeviceError(dv,C.byref(e))
    L.oidnReleaseFilter.argtypes=[P]; L.oidnReleaseFilter(f)
    L.oidnReleaseDevice.argtypes=[P]; L.oidnReleaseDevice(dv)
    if e.value: raise RuntimeError(e.value)
    return o
