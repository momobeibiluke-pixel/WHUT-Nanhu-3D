using UnityEngine;
public class NanhuOrbit:MonoBehaviour {
 Vector3 pivot=new Vector3(44,18,92);
 float yaw=14,pitch=23,dist=185;
 bool overview;
 void LateUpdate(){
 if(Input.GetKeyDown(KeyCode.Home)){pivot=new Vector3(44,18,92);yaw=14;pitch=23;dist=185;overview=false;}
 if(Input.GetKeyDown(KeyCode.M)){overview=!overview;pivot=overview?Vector3.zero:new Vector3(44,18,92);dist=overview?1550:185;pitch=overview?82:23;yaw=overview?0:14;}
 if(Input.GetMouseButton(1)){yaw+=Input.GetAxis("Mouse X")*3;pitch=Mathf.Clamp(pitch-Input.GetAxis("Mouse Y")*3,5,89);}
 dist=Mathf.Clamp(dist*Mathf.Exp(-Input.mouseScrollDelta.y*.12f),15,2000);
 pivot+=Quaternion.Euler(0,yaw,0)*new Vector3(Input.GetAxisRaw("Horizontal"),0,Input.GetAxisRaw("Vertical"))*Time.deltaTime*dist*.38f;
 var q=Quaternion.Euler(pitch,yaw,0);
 transform.SetPositionAndRotation(pivot-q*Vector3.forward*dist,q);
 }
}
