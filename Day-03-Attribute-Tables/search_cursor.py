import arcpy

# 1. Définition de l'espace de travail (Dossier ou Geodatabase)
arcpy.env.workspace = r"C:\ArcPy_Challenge\Data"  # À adapter selon votre dossier local
arcpy.env.overwriteOutput = True

print("=== INSPECTION DES DONNÉES VECTORIELLES ===")

# 2. Lister toutes les Feature Classes
feature_classes = arcpy.ListFeatureClasses()

if feature_classes:
    print(f"Nombre de couches trouvées : {len(feature_classes)}\n")
    
    for fc in feature_classes:
        # 3. Récupération des propriétés géométriques et spatiales
        desc = arcpy.Describe(fc)
        print(f"--- Couche : {fc} ---")
        print(f"  • Type de géométrie : {desc.shapeType}")
        print(f"  • Système de projection : {desc.spatialReference.name}")
        
        # 4. Compter le nombre d'entités dans la couche
        count = arcpy.management.GetCount(fc)
        print(f"  • Nombre d'entités : {count[0]}")
        
        # 5. Lister les champs de la table d'attributs
        fields = arcpy.ListFields(fc)
        field_names = [f.name for f in fields]
        print(f"  • Champs ({len(fields)}) : {', '.join(field_names[:5])}...\n")
else:
    print("Aucune Feature Class trouvée dans l'espace de travail.")
