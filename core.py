def evaluate(data):
    if not isinstance(data,dict) or set(data) != {'target_width', 'height', 'width', 'target_height'}: raise ValueError("fields")
    width = data['width']
    height = data['height']
    target_width = data['target_width']
    target_height = data['target_height']
    if min(width,height,target_width,target_height)<=0: raise ValueError('dimensions')
    scale=min(target_width/width,target_height/height)
    return {'width':int(width*scale),'height':int(height*scale)}
