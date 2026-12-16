# kontrak teknis

biar kerjaan 3 orang langsung nyambung.

## interaksi
semua objek yang bisa ditekan e pake interface yang sama:

```csharp
public interface IInteractable
{
    string GetPromptText();
    void Interact(Node3D interactor);
}
```

## lantai buat suara langkah
lantai dikasih group sesuai bahannya:
- surface_wood buat kayu
- surface_stone buat batu, beton, keramik
- surface_metal buat besi sama karpet

## aset blender
1 unit blender = 1 meter. origin di bawah tengah biar gampang ditaruh di lantai.
material dikasih langsung di skrip python, ekspornya .glb.

## git
branch masing masing dev-level1, dev-level2, dev-level3.
jangan edit tscn punya orang lain.
