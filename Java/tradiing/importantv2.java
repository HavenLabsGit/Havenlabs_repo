const predef = require("./tools/predef");
const meta = require("./tools/meta");
const {px, du, op} = require('./tools/graphics');

// Global variables
color = '';
pixel_y = 0;
du_x = 0;
silverbullet_flag = false;
powerhour_flag = false;
killzone_flag = false;
test = false;

function silverBulletLines(date_time_value){

    console.log(date_time_value);
    // London Silver Bullet 3AM Est
    if (date_time_value instanceof Date && !isNaN(date_time_value)) {
       if (date_time_value.getUTCHours() >= 8 && date_time_value.getUTCHours() <= 9 && silverbullet_flag == true) {
           if(date_time_value.getUTCHours() == 9  && date_time_value.getUTCMinutes() > 0){
               return true;
           }
           color = '#C0C0C0';
           du_x = 1;
           if((date_time_value.getUTCHours() == 9  && date_time_value.getUTCMinutes() == 0)){
               du_x = 0.01;
           }
            return true;
        }


        // New York Morning Silver Bullet
        else if (date_time_value.getUTCHours() >= 15 && date_time_value.getUTCHours() <= 16 && silverbullet_flag == true) {
             if(date_time_value.getUTCHours() == 16  && date_time_value.getUTCMinutes() > 0){
               return false;
              }

            color = '#C0C0C0';
            du_x = 1;
            if((date_time_value.getUTCHours() == 16  && date_time_value.getUTCMinutes() == 0)){
               du_x = 0.01;
           }

            return true;
        }

               // New York Afternoon Silver Bullet
        else if (date_time_value.getUTCHours() >= 19 && date_time_value.getUTCHours() <= 20  && silverbullet_flag == true) {
             if(date_time_value.getUTCHours() == 20  && date_time_value.getUTCMinutes() > 0){
               return false;
           }

            du_x = 1;
            color = '#C0C0C0';
            if((date_time_value.getUTCHours() === 20  && date_time_value.getUTCMinutes() === 0)){
               du_x = 0.01;
           }
            return true;
        }



         else {
            console.log("ERROR");
            return false;
            }
        }
}



function killzone(date_time_value){

       // London KillZone
        if (date_time_value.getUTCHours() >= 7 && date_time_value.getUTCHours() <= 10 && killzone_flag == true) {
             if(date_time_value.getUTCHours() == 10  && date_time_value.getUTCMinutes() > 0){
               return false
           }
            color = '#FB4934';
            du_x = 1;
            if((date_time_value.getUTCHours() === 10  && date_time_value.getUTCMinutes() === 0)){
               du_x = 0.01;
           }
            return true;
        }



        // Asian KillZone
        else if (date_time_value.getUTCHours() >= 1 && date_time_value.getUTCHours() <= 5 && killzone_flag == true) {
             if(date_time_value.getUTCHours() == 5  && date_time_value.getUTCMinutes() > 0){
               return false
           }
            color = '#91941C';
            du_x = 1;
            if((date_time_value.getUTCHours() === 5  && date_time_value.getUTCMinutes() === 0)){
               du_x = 0.01;
           }
            return true;
        }

         else {
            console.log("ERROR");
            return false;
            }

}

class ImportantTimes {

    init(){}

   map(d) {

        const times = d.timestamp();
        const silverDraw = silverBulletLines(times);
        const killerDraw = killzone(times);
        const location = SilverBulletText(times);

        if (this.props.SilverBullet == true){
            silverbullet_flag = true;
            }

        else {
            silverbullet_flag = false;
        }

        if (this.props.KillZone == true){
            killzone_flag = true;
            }

        else{
            killzone_flag = false;
        }
        return{
            graphics: silverDraw || killzones {
                items: [{
                 tag: 'Shapes',
                 key: 'rects',
                 //the rectangle is a primitve
                 primitives: [{
                         tag: 'Rectangle',
                         position: {
                             x: du(d.index()),
                             y: du(pixel_y),
                         },
                         size: {
                             height: px(10),
                             width: du(du_x)
                         }
                     }
                 ],
                 fillStyle: {
                     color: color
                 }
             },
               {
                tag: "Text",
                key: "ex",
                point: {
                    x: op(du(d.index()), '+', du(0)),
                    y: du(-100),
            },
            text: "",
            style: { fontSize: 18, fontWeight: "bold", fill: '#FB4934' },
            textAlignment: "rightMiddle"
                },
            ],
        }
        }
    }
}


module.exports = {
    name: "Rectangle Zones",
    description: "ICT Rectangle Zones",
    params: {
        SilverBullet: predef.paramSpecs.bool(true),
      //  PowerHour: predef.paramSpecs.bool(true),
        KillZone: predef.paramSpecs.bool(true)
    },
    areaChoice: meta.AreaChoice.NEW,
    calculator: ImportantTimes,
    tags: ["ICT"],
}
