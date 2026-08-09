tweet = input("INGRESE SU TWEET: ")
if len(tweet) > 20:
    print("HA SOBREPASADO EL LíMITE DE SU PUBLICACIÓN")
elif not tweet:
    print("NO SE PUEDE PUBLICAR TWEET VACÍO")
else:
    print("SU TWEET HA SIDO PUBLICADO")
