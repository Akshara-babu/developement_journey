
social_media_posts=[

    [1,"good morning",400,600,"akshara"],#0
    #0        1        2   3     4
    [2,"good evening",200,800,"akshaya"],#1
    [3,"have a nice day",100,200,"sona"],#2
    [4,"fashion world",800,900,"sujith"],#3

]

print(social_media_posts[0][2])
print(social_media_posts[2][3])



all_fb_view=[lst[2]for lst in social_media_posts]

print(all_fb_view)



all_insta_view=[lst[3]for lst in social_media_posts]

print(all_insta_view)

fashion_world_filter=[lst[4] for lst in social_media_posts if lst[1]=="fashion world"]
print(fashion_world_filter)


#---------------------------------------------------------------------------------------


all_names=[lst[4] for lst in social_media_posts]

print(all_names)

#----------------------------------------------------------------------------------------

highest_insta_view=max([lst[3]for  lst in social_media_posts ])
print(highest_insta_view)
highest_insta_view=[lst[4] for lst in social_media_posts if lst[3]==highest_insta_view]
print(highest_insta_view)

#-----------------------------------------------------------------------------------------

minimum_fb_view=min([lst[4]for lst in social_media_posts ])
print(minimum_fb_view)
minimum_fb_view=[lst[4] for lst in social_media_posts if lst[3]==minimum_fb_view]
print(minimum_fb_view)